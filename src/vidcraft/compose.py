"""
Compose System
Orchestrates script -> animation -> audio -> final video
"""

from dataclasses import dataclass, field
from typing import Dict, List, Optional, Any, Callable
from enum import Enum
from pathlib import Path
from typing import Optional, List
import json
import subprocess
import shutil
from datetime import datetime

from .script_templates import BaseTemplate, ScriptSegment, get_template, list_templates
from .characters import Character, init_default_characters, get_character
from .animation import (
    AnimationStyle, AnimationSegment, AnimationJob, StyleConfig,
    get_engine, get_style_config, AnimationBackend
)
from .audio import (
    AudioSegment, AudioJob, TTSConfig, TTSEngine, SFXCue, MusicTrack,
    get_tts_engine, mix_audio_segments, normalize_audio, concatenate_audio,
    create_emotion_sfx, create_sfx_cue, get_audio_duration
)


class VideoFormat(Enum):
    """Output video formats."""
    YOUTUBE_LONG = "youtube_long"       # 16:9, 1080p/4K, 5-10 min
    YOUTUBE_SHORTS = "youtube_shorts"   # 9:16, 1080x1920, 60-180s
    INSTAGRAM_REELS = "instagram_reels" # 9:16, 1080x1920, 60-90s
    TIKTOK = "tiktok"                   # 9:16, 1080x1920, 15-60s
    TWITTER = "twitter"                 # 16:9 or 1:1, 1080p, 140s


@dataclass
class VideoFormatConfig:
    """Configuration for each output format."""
    format: VideoFormat
    resolution: tuple
    fps: int
    max_duration_sec: int
    min_duration_sec: int
    aspect_ratio: str
    bitrate: str = "8M"
    audio_bitrate: str = "192k"
    codec: str = "libx264"
    preset: str = "slow"
    crf: int = 18
    target_lufs: float = -14.0  # Audio normalization target

    # Platform-specific
    title_max_chars: int = 100
    description_max_chars: int = 5000
    tags_max: int = 15
    thumbnail_required: bool = True


DEFAULT_FORMAT_CONFIGS: Dict[VideoFormat, VideoFormatConfig] = {
    VideoFormat.YOUTUBE_LONG: VideoFormatConfig(
        format=VideoFormat.YOUTUBE_LONG,
        resolution=(1920, 1080),
        fps=30,
        max_duration_sec=600,  # 10 min
        min_duration_sec=300,  # 5 min
        aspect_ratio="16:9",
        bitrate="12M",
        audio_bitrate="256k",
        crf=16,
    ),
    VideoFormat.YOUTUBE_SHORTS: VideoFormatConfig(
        format=VideoFormat.YOUTUBE_SHORTS,
        resolution=(1080, 1920),
        fps=30,
        max_duration_sec=180,  # 3 min
        min_duration_sec=60,   # 1 min
        aspect_ratio="9:16",
        bitrate="8M",
        crf=18,
    ),
    VideoFormat.INSTAGRAM_REELS: VideoFormatConfig(
        format=VideoFormat.INSTAGRAM_REELS,
        resolution=(1080, 1920),
        fps=30,
        max_duration_sec=90,
        min_duration_sec=15,
        aspect_ratio="9:16",
        bitrate="8M",
        crf=20,
    ),
    VideoFormat.TIKTOK: VideoFormatConfig(
        format=VideoFormat.TIKTOK,
        resolution=(1080, 1920),
        fps=30,
        max_duration_sec=60,
        min_duration_sec=15,
        aspect_ratio="9:16",
        bitrate="6M",
        crf=22,
    ),
    VideoFormat.TWITTER: VideoFormatConfig(
        format=VideoFormat.TWITTER,
        resolution=(1920, 1080),
        fps=30,
        max_duration_sec=140,
        min_duration_sec=5,
        aspect_ratio="16:9",
        bitrate="8M",
        crf=20,
    ),
}


@dataclass
class ComposeJob:
    """Complete video composition job."""
    # Identity
    job_id: str
    channel_id: str
    topic: str
    
    # Content
    template_id: str
    template: BaseTemplate
    script_segments: List[ScriptSegment]
    
    # Style
    animation_style: AnimationStyle
    style_config: StyleConfig
    animation_segments: List[AnimationSegment] = field(default_factory=list)
    
    # Characters
    characters: Dict[str, Character] = field(default_factory=dict)
    
    # Audio
    tts_config: TTSConfig = field(default_factory=TTSConfig)
    audio_segments: List[AudioSegment] = field(default_factory=list)
    
    # Output formats
    output_formats: List[VideoFormat] = field(default_factory=lambda: [VideoFormat.YOUTUBE_LONG])
    format_configs: Dict[VideoFormat, VideoFormatConfig] = field(default_factory=dict)
    
    # Paths
    work_dir: Path = field(default_factory=lambda: Path("output"))
    output_dir: Path = field(default_factory=lambda: Path("output/final"))
    
    # Metadata
    title: str = ""
    description: str = ""
    tags: List[str] = field(default_factory=list)
    thumbnail_prompt: str = ""
    created_at: str = field(default_factory=lambda: datetime.now().isoformat())
    status: str = "pending"  # pending, scripting, animating, audio, composing, rendering, done, failed
    progress: float = 0.0
    error: Optional[str] = None
    
    # Timing
    total_duration: float = 0.0
    target_duration: float = 0.0
    
    # Custom metadata (optional overrides)
    _custom_title: Optional[str] = None
    _custom_description: Optional[str] = None
    _custom_tags: Optional[List[str]] = None
    
    def __post_init__(self):
        # Set default format configs
        for fmt in self.output_formats:
            if fmt not in self.format_configs:
                self.format_configs[fmt] = DEFAULT_FORMAT_CONFIGS[fmt]
        
        # Create directories
        self.work_dir.mkdir(parents=True, exist_ok=True)
        self.output_dir.mkdir(parents=True, exist_ok=True)
    
    def to_dict(self) -> dict:
        return {
            "job_id": self.job_id,
            "channel_id": self.channel_id,
            "topic": self.topic,
            "template_id": self.template_id,
            "animation_style": self.animation_style.value,
            "output_formats": [f.value for f in self.output_formats],
            "title": self.title,
            "description": self.description,
            "tags": self.tags,
            "thumbnail_prompt": self.thumbnail_prompt,
            "created_at": self.created_at,
            "status": self.status,
            "progress": self.progress,
            "total_duration": self.total_duration,
            "target_duration": self.target_duration,
        }
    
    def save(self, path: Optional[Path] = None) -> Path:
        """Save job to JSON."""
        if path is None:
            path = self.work_dir / f"{self.job_id}.json"
        path.write_text(json.dumps(self.to_dict(), indent=2))
        return path
    
    @classmethod
    def load(cls, path: Path) -> "ComposeJob":
        """Load job from JSON."""
        data = json.loads(path.read_text())
        # Reconstruct would need full object restoration
        return cls(**data)


class VideoComposer:
    """Main orchestrator for video generation."""
    
    def __init__(self, job: ComposeJob):
        self.job = job
        self.temp_dir = job.work_dir / "temp" / job.job_id
        self.temp_dir.mkdir(parents=True, exist_ok=True)
        
        # Initialize characters if not provided
        if not job.characters:
            job.characters = init_default_characters(job.topic)
    
    def run(self, progress_callback: Optional[Callable[[float, str], None]] = None) -> List[Path]:
        """Run complete pipeline."""
        try:
            outputs = []
            
            # Stage 1: Script Generation
            self._update_progress(0.05, "Generating script...", progress_callback)
            self._generate_script()
            
            # Stage 2: Animation Segments
            self._update_progress(0.15, "Planning animation...", progress_callback)
            self._plan_animation()
            
            # Stage 3: Audio Generation
            self._update_progress(0.25, "Generating audio...", progress_callback)
            audio_paths = self._generate_audio(progress_callback)
            
            # Stage 4: Animation Generation
            self._update_progress(0.45, "Generating animation...", progress_callback)
            video_paths = self._generate_animation(progress_callback)
            
            # Stage 5: Compose & Render
            self._update_progress(0.75, "Composing final video...", progress_callback)
            outputs = self._compose_and_render(audio_paths, video_paths, progress_callback)
            
            # Stage 6: Finalize
            self._update_progress(0.95, "Finalizing...", progress_callback)
            self._finalize(outputs)
            
            self._update_progress(1.0, "Done!", progress_callback)
            self.job.status = "done"
            self.job.save()
            
            return outputs
            
        except Exception as e:
            self.job.status = "failed"
            self.job.error = str(e)
            self.job.save()
            raise
    
    def _update_progress(self, progress: float, message: str, callback: Optional[Callable] = None):
        self.job.progress = progress
        self.job.save()
        if callback:
            callback(progress, message)
        print(f"[{progress*100:.0f}%] {message}")
    
    def _generate_script(self):
        """Generate script from template."""
        template = get_template(self.job.template_id, topic=self.job.topic)
        self.job.template = template
        self.job.script_segments = template.generate_segments()
        
        # Use custom title if provided, otherwise generate from template
        if self.job._custom_title:
            self.job.title = self.job._custom_title
        else:
            self.job.title = template.generate_title()
        
        # Calculate total duration
        self.job.total_duration = sum(s.duration_sec for s in self.job.script_segments)
        self.job.target_duration = self.job.total_duration
        
        # Generate description and tags (use custom if provided)
        if self.job._custom_description:
            self.job.description = self.job._custom_description
        else:
            self.job.description = self._generate_description()
            
        if self.job._custom_tags:
            self.job.tags = self.job._custom_tags
        else:
            self.job.tags = self._generate_tags()
            
        self.job.thumbnail_prompt = self._generate_thumbnail_prompt()
        
        self.job.save()
    
    def _plan_animation(self):
        """Convert script segments to animation segments."""
        style_config = get_style_config(self.job.animation_style)
        self.job.style_config = style_config
        
        for i, seg in enumerate(self.job.script_segments):
            anim_seg = AnimationSegment(
                id=f"anim_{seg.id}_{i}",
                script_segment_id=seg.id,
                character_ids=seg.characters,
                location=seg.location,
                emotion=seg.emotion,
                duration_sec=seg.duration_sec,
                camera_angle=self._determine_camera_angle(seg),
                camera_movement=self._determine_camera_movement(seg),
                background=seg.location,
                lighting=self._determine_lighting(seg),
                positive_prompt=self._build_animation_prompt(seg, style_config),
                negative_prompt=style_config.negative_prompt_template,
                reference_images=self._get_reference_images(seg.characters),
                lip_sync=True,
            )
            self.job.animation_segments.append(anim_seg)
        
        self.job.save()
    
    def _generate_audio(self, progress_callback: Optional[Callable] = None) -> List[Path]:
        """Generate audio for all segments."""
        tts_engine = get_tts_engine(self.job.tts_config.engine, self.job.tts_config)
        audio_paths = []
        
        for i, seg in enumerate(self.job.script_segments):
            self._update_progress(0.25 + (i / len(self.job.script_segments)) * 0.2, 
                                f"Audio {i+1}/{len(self.job.script_segments)}: {seg.title}", progress_callback)
            
            # Create audio segment
            audio_seg = AudioSegment(
                segment_id=seg.id,
                script_text=seg.content,
                tts_config=self.job.tts_config,
            )
            
            # Add emotion-based SFX
            audio_seg.sfx_cues = create_emotion_sfx(seg.emotion, 0.5, intensity=0.8)
            
            # Add specific audio cues from script
            for cue_name in seg.audio_cues:
                audio_seg.sfx_cues.append(create_sfx_cue(cue_name, 0.0, layer=1))
            
            # Add background music (one track for whole video, or per segment)
            if i == 0:
                # Add music to first segment
                audio_seg.music_tracks.append(MusicTrack(
                    id=f"music_{self.job.job_id}",
                    genre=self._select_music_genre(),
                    mood=self._select_music_mood(seg.emotion),
                    file_path=self._get_music_file(self._select_music_genre()),
                    start_time=0,
                    duration=self.job.total_duration,
                    volume=0.25,
                    fade_in=3.0,
                    fade_out=5.0,
                    loop=True,
                    duck_under_voice=True,
                ))
            
            self.job.audio_segments.append(audio_seg)
            
            # Generate TTS
            tts_output = self.temp_dir / f"tts_{seg.id}.wav"
            tts_engine.synthesize(seg.content, tts_output)
            
            # Mix segment audio (TTS + SFX + Music)
            segment_output = self.temp_dir / f"audio_{seg.id}.wav"
            self._mix_segment_audio(audio_seg, tts_output, segment_output)
            
            audio_paths.append(segment_output)
        
        return audio_paths
    
    def _generate_animation(self, progress_callback: Optional[Callable] = None) -> List[Path]:
        """Generate animation for all segments."""
        engine = get_engine(self.job.style_config.backend, self.job.style_config)
        video_paths = []
        
        # Prepare character data for engine
        character_data = {char_id: char.to_dict() for char_id, char in self.job.characters.items()}
        
        for i, anim_seg in enumerate(self.job.animation_segments):
            self._update_progress(0.45 + (i / len(self.job.animation_segments)) * 0.3,
                                f"Animation {i+1}/{len(self.job.animation_segments)}", progress_callback)
            
            # Set audio path for lip sync
            audio_path = self.temp_dir / f"audio_{anim_seg.script_segment_id}.wav"
            if audio_path.exists():
                anim_seg.audio_path = str(audio_path)
            
            # Generate
            output_path = engine.generate_segment(anim_seg, character_data)
            video_paths.append(output_path)
        
        return video_paths
    
    def _compose_and_render(
        self,
        audio_paths: List[Path],
        video_paths: List[Path],
        progress_callback: Optional[Callable] = None,
    ) -> List[Path]:
        """Compose audio + video and render for each format."""
        outputs = []
        
        # First, concatenate video segments
        full_video = self.temp_dir / "full_video.mp4"
        self._concatenate_videos(video_paths, full_video)
        
        # Concatenate audio segments
        full_audio = self.temp_dir / "full_audio.wav"
        # Filter valid audio files
        valid_audio = [p for p in audio_paths if p.exists() and p.stat().st_size > 0]
        if not valid_audio:
            raise RuntimeError("No valid audio segments to concatenate")
        concatenate_audio(valid_audio, full_audio)
        
        # Normalize audio
        normalized_audio = self.temp_dir / "full_audio_normalized.wav"
        first_fmt = self.job.output_formats[0] if self.job.output_formats else VideoFormat.YOUTUBE_LONG
        target_lufs = self.job.format_configs.get(first_fmt, DEFAULT_FORMAT_CONFIGS[first_fmt]).target_lufs if hasattr(self.job.format_configs.get(first_fmt, DEFAULT_FORMAT_CONFIGS[first_fmt]), 'target_lufs') else -14.0
        normalize_audio(full_audio, normalized_audio, target_lufs)
        
        # Render for each format
        for fmt in self.job.output_formats:
            fmt_config = self.job.format_configs.get(fmt, DEFAULT_FORMAT_CONFIGS[fmt])
            output_path = self.job.output_dir / f"{self.job.job_id}_{fmt.value}.mp4"
            
            self._update_progress(0.85, f"Rendering {fmt.value}...", progress_callback)
            
            self._render_format(
                video_input=full_video,
                audio_input=normalized_audio,
                output_path=output_path,
                config=fmt_config,
            )
            
            outputs.append(output_path)
        
        return outputs
    
    def _finalize(self, outputs: List[Path]):
        """Finalize job - generate metadata, thumbnails, etc."""
        # Generate metadata JSON
        metadata = {
            "job_id": self.job.job_id,
            "title": self.job.title,
            "description": self.job.description,
            "tags": self.job.tags,
            "duration": self.job.total_duration,
            "formats": {fmt.value: str(p) for fmt, p in zip(self.job.output_formats, outputs)},
            "template": self.job.template_id,
            "style": self.job.animation_style.value,
            "topic": self.job.topic,
            "created_at": self.job.created_at,
        }
        
        metadata_path = self.job.output_dir / f"{self.job.job_id}_metadata.json"
        metadata_path.write_text(json.dumps(metadata, indent=2))
        
        # Generate thumbnail (placeholder - would use AI image gen)
        self._generate_thumbnail(outputs[0] if outputs else None)
        
        # Generate upload package
        self._generate_upload_package(outputs, metadata)
    
    # Helper methods
    def _determine_camera_angle(self, seg: ScriptSegment) -> str:
        emotion_angles = {
            "vulnerable": "close_up",
            "broken": "close_up",
            "intimate": "extreme_close_up",
            "teaching": "medium_shot",
            "analytical": "medium_shot",
            "storytelling": "medium_shot",
            "confident": "medium_shot",
            "excited": "medium_shot",
            "determined": "low_angle",
            "surreal": "dutch_angle",
        }
        return emotion_angles.get(seg.emotion, "medium_shot")
    
    def _determine_camera_movement(self, seg: ScriptSegment) -> str:
        emotion_movements = {
            "excited": "zoom_in",
            "determined": "push_in",
            "vulnerable": "static",
            "broken": "static",
            "storytelling": "slow_pan",
            "teaching": "static",
            "analytical": "static",
            "surreal": "slow_rotate",
            "healing": "pull_out",
        }
        return emotion_movements.get(seg.emotion, "static")
    
    def _determine_lighting(self, seg: ScriptSegment) -> str:
        emotion_lighting = {
            "vulnerable": "warm",
            "broken": "dark",
            "sad": "cool",
            "angry": "dramatic",
            "happy": "warm",
            "excited": "bright",
            "confident": "bright",
            "determined": "dramatic",
            "surreal": "cool",
            "healing": "warm",
            "nostalgic": "warm",
            "storytelling": "neutral",
        }
        return emotion_lighting.get(seg.emotion, "neutral")
    
    def _build_animation_prompt(self, seg: ScriptSegment, style_config: StyleConfig) -> str:
        """Build animation prompt from script segment."""
        char_names = ", ".join(seg.characters)
        action = seg.visual_notes.split(".")[0] if seg.visual_notes else f"{seg.emotion} {seg.title.lower()}"
        
        template = style_config.positive_prompt_template
        prompt = template.format(
            character=char_names,
            action=action,
            emotion=seg.emotion,
            location=seg.location,
        )
        
        # Add visual notes
        if seg.visual_notes:
            prompt += f", {seg.visual_notes}"
        
        return prompt
    
    def _get_reference_images(self, character_ids: List[str]) -> List[str]:
        """Get reference images for characters."""
        refs = []
        for cid in character_ids:
            char = self.job.characters.get(cid)
            if char and char.visual:
                # Would return actual reference image paths
                pass
        return refs
    
    def _select_music_genre(self) -> str:
        """Select music genre based on topic/template."""
        genre_map = {
            "road_to_subs": "synthwave",
            "quit_job": "lofi",
            "how_i_grew": "synthwave",
            "burnout": "ambient",
            "gamer_to_creator": "chiptune",
            "viral_video": "phonk",
            "day_in_life": "lofi",
            "earnings_reveal": "corporate",
        }
        return genre_map.get(self.job.template_id, "lofi")
    
    def _select_music_mood(self, emotion: str) -> str:
        """Select music mood based on emotion."""
        mood_map = {
            "excited": "energetic",
            "happy": "happy",
            "sad": "sad",
            "angry": "tense",
            "vulnerable": "calm",
            "confident": "energetic",
            "determined": "energetic",
            "healing": "calm",
            "nostalgic": "calm",
            "storytelling": "mysterious",
            "teaching": "calm",
            "analytical": "calm",
        }
        return mood_map.get(emotion, "calm")
    
    def _get_music_file(self, genre: str) -> str:
        """Get music file path for genre."""
        # Would return actual royalty-free music file
        return f"assets/music/{genre}_background.wav"
    
    def _generate_description(self) -> str:
        """Generate video description."""
        template = self.job.template
        return f"""{template.generate_hook()}

In this video, I break down the exact strategies, mistakes, and systems that took me from 0 to 100k subscribers in the {self.job.topic} niche.

📋 TIMESTAMPS:
{self._generate_timestamps()}

🔗 RESOURCES:
• Notion Template: [link]
• My Gear: [link]
• Newsletter: [link]

🎮 CONNECT:
• Discord: [link]
• Twitter: [link]
• Instagram: [link]

#{"#"}gaming #{self.job.topic} #contentcreator #youtubegrowth #{"#"}creatorjourney"""
    
    def _generate_timestamps(self) -> str:
        """Generate timestamp list."""
        timestamps = []
        current_time = 0
        for seg in self.job.script_segments:
            mins = current_time // 60
            secs = current_time % 60
            timestamps.append(f"{int(mins)}:{int(secs):02d} {seg.title}")
            current_time += seg.duration_sec
        return "\n".join(timestamps)
    
    def _generate_tags(self) -> List[str]:
        """Generate tags."""
        base_tags = ["gaming", "content creator", "youtube growth", "creator journey", self.job.topic]
        template_tags = {
            "road_to_subs": ["how to grow on youtube", "youtube tips", "subscriber growth"],
            "quit_job": ["quit my job", "full time creator", "creator income"],
            "how_i_grew": ["youtube strategy", "content strategy", "channel growth"],
            "burnout": ["creator burnout", "mental health", "work life balance"],
            "gamer_to_creator": ["gamer to creator", "start youtube", "beginner youtuber"],
            "viral_video": ["viral video", "youtube algorithm", "viral strategy"],
            "day_in_life": ["day in the life", "creator routine", "youtuber schedule"],
            "earnings_reveal": ["youtube earnings", "how much youtubers make", "adsense revenue"],
        }
        return base_tags + template_tags.get(self.job.template_id, [])
    
    def _generate_thumbnail_prompt(self) -> str:
        """Generate thumbnail prompt."""
        template = self.job.template
        return f"YouTube thumbnail, {self.job.topic} creator, {template.NAME}, bold text, high contrast, expressive face, 1280x720"
    
    def _mix_segment_audio(self, audio_seg: AudioSegment, tts_path: Path, output_path: Path):
        """Mix TTS + SFX + Music for one segment."""
        # Simplified - just copy TTS for now
        # Real implementation would use ffmpeg filter_complex
        shutil.copy2(tts_path, output_path)
    
    def _concatenate_videos(self, video_paths: List[Path], output_path: Path):
        """Concatenate video segments with re-encoding for compatibility."""
        # Filter existing videos
        valid_paths = [p for p in video_paths if p.exists() and p.stat().st_size > 0]
        if not valid_paths:
            raise RuntimeError("No valid video segments to concatenate")
        
        concat_file = self.temp_dir / "video_concat.txt"
        with open(concat_file, "w") as f:
            for p in valid_paths:
                f.write(f"file '{p.absolute()}'\n")
        
        # Re-encode during concat to handle different codecs/resolutions/fps
        # Use libx264 with consistent parameters
        cmd = [
            "ffmpeg", "-y", "-f", "concat", "-safe", "0",
            "-i", str(concat_file),
            "-c:v", "libx264",
            "-preset", "medium",
            "-crf", "20",
            "-pix_fmt", "yuv420p",
            "-r", "30",
            "-c:a", "aac",
            "-b:a", "192k",
            "-ar", "48000",
            str(output_path)
        ]
        result = subprocess.run(cmd, capture_output=True, text=True)
        if result.returncode != 0:
            print(f"FFmpeg concat stderr: {result.stderr}")
            raise RuntimeError(f"Video concatenation failed: {result.stderr}")
        concat_file.unlink()
    
    def _render_format(
        self,
        video_input: Path,
        audio_input: Path,
        output_path: Path,
        config: VideoFormatConfig,
    ):
        """Render video for specific format."""
        # Scale/pad for aspect ratio
        w, h = config.resolution
        
        if config.aspect_ratio == "9:16":
            # Vertical - crop center or pad
            vf = f"scale={w}:{h}:force_original_aspect_ratio=decrease,pad={w}:{h}:(ow-iw)/2:(oh-ih)/2:color=black"
        else:
            # Horizontal
            vf = f"scale={w}:{h}:force_original_aspect_ratio=decrease,pad={w}:{h}:(ow-iw)/2:(oh-ih)/2:color=black"
        
        cmd = [
            "ffmpeg", "-y",
            "-i", str(video_input),
            "-i", str(audio_input),
            "-vf", vf,
            "-c:v", config.codec,
            "-preset", config.preset,
            "-crf", str(config.crf),
            "-b:v", config.bitrate,
            "-c:a", "aac",
            "-b:a", config.audio_bitrate,
            "-ar", "48000",
            "-movflags", "+faststart",
            "-shortest",
            str(output_path)
        ]
        subprocess.run(cmd, check=True, capture_output=True)
    
    def _generate_thumbnail(self, video_path: Optional[Path]):
        """Generate thumbnail from video."""
        if not video_path or not video_path.exists():
            return
        
        thumb_path = self.job.output_dir / f"{self.job.job_id}_thumbnail.jpg"
        # Extract frame at 10% or use AI generation
        cmd = [
            "ffmpeg", "-y", "-i", str(video_path),
            "-ss", "00:00:05", "-vframes", "1",
            "-vf", "scale=1280:720:force_original_aspect_ratio=decrease,pad=1280:720:(ow-iw)/2:(oh-ih)/2:color=black",
            str(thumb_path)
        ]
        subprocess.run(cmd, capture_output=True)
    
    def _generate_upload_package(self, outputs: List[Path], metadata: dict):
        """Generate upload-ready package."""
        package_dir = self.job.output_dir / f"{self.job.job_id}_upload"
        package_dir.mkdir(exist_ok=True)
        
        # Copy final videos
        for out in outputs:
            shutil.copy2(out, package_dir / out.name)
        
        # Copy metadata
        shutil.copy2(self.job.output_dir / f"{self.job.job_id}_metadata.json", package_dir / "metadata.json")
        
        # Copy thumbnail
        thumb = self.job.output_dir / f"{self.job.job_id}_thumbnail.jpg"
        if thumb.exists():
            shutil.copy2(thumb, package_dir / "thumbnail.jpg")
        
        # Generate upload.txt with title, description, tags
        upload_txt = package_dir / "upload.txt"
        upload_txt.write_text(f"""TITLE:
{self.job.title}

DESCRIPTION:
{self.job.description}

TAGS:
{", ".join(self.job.tags)}

THUMBNAIL: thumbnail.jpg
""")


def create_job(
    channel_id: str,
    topic: str,
    template_id: str,
    animation_style: AnimationStyle,
    output_formats: List[VideoFormat] = None,
    tts_engine: TTSEngine = TTSEngine.EDGE_TTS,
    voice_id: str = "male_narrator_deep",
    work_dir: Path = Path("output"),
    custom_title: str = None,
    custom_description: str = None,
    custom_tags: List[str] = None,
) -> ComposeJob:
    """Factory function to create a new compose job."""
    import uuid
    
    job_id = f"{channel_id}_{template_id}_{uuid.uuid4().hex[:8]}"
    
    if output_formats is None:
        # Default based on template duration
        template = get_template(template_id, topic=topic)
        if template.DEFAULT_DURATION_SEC <= 180:
            output_formats = [VideoFormat.YOUTUBE_SHORTS, VideoFormat.INSTAGRAM_REELS, VideoFormat.TIKTOK]
        else:
            output_formats = [VideoFormat.YOUTUBE_LONG]
    
    tts_config = TTSConfig(
        engine=tts_engine,
        voice_id=voice_id,
    )
    
    job = ComposeJob(
        job_id=job_id,
        channel_id=channel_id,
        topic=topic,
        template_id=template_id,
        template=None,  # Will be set in _generate_script
        script_segments=[],
        animation_style=animation_style,
        style_config=None,  # Will be set in _plan_animation
        tts_config=tts_config,
        output_formats=output_formats,
        work_dir=work_dir,
        output_dir=work_dir / "final",
    )
    
    # Store custom metadata for later use
    job._custom_title = custom_title
    job._custom_description = custom_description
    job._custom_tags = custom_tags
    
    return job


__all__ = [
    "VideoFormat",
    "VideoFormatConfig",
    "DEFAULT_FORMAT_CONFIGS",
    "ComposeJob",
    "VideoComposer",
    "create_job",
]