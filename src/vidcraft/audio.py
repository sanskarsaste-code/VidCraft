"""
Audio System
TTS, Sound Effects, Music - Complete sound design for videos
"""

from dataclasses import dataclass, field
from typing import Dict, List, Optional, Any, Callable
from enum import Enum
from pathlib import Path
import json
import subprocess
import hashlib


class TTSEngine(Enum):
    """Supported TTS engines."""
    XTTS_V2 = "xtts_v2"           # Coqui XTTS v2 - best for cloning
    BARK = "bark"                 # Suno Bark - expressive
    COQUI_TTS = "coqui_tts"       # Coqui TTS - various models
    EDGE_TTS = "edge_tts"         # Microsoft Edge TTS - free, good quality
    PIPER = "piper"               # Piper - fast, local
    ELEVENLABS = "elevenlabs"     # ElevenLabs API - paid, best quality
    FISH_AUDIO = "fish_audio"     # Fish Audio - good cloning
    NVIDIA_NEMO = "nvidia_nemo"   # NeMo TTS - local
    KOKORO = "kokoro"             # Kokoro - fast, local (fallback to Piper)


class SFXCategory(Enum):
    """Sound effect categories."""
    UI = "ui"                     # Clicks, pops, whooshes
    TRANSITION = "transition"     # Scene changes, wipes
    EMOTION = "emotion"           # Heartbeat, gasp, sigh
    IMPACT = "impact"             # Hits, punches, crashes
    AMBIENT = "ambient"           # Room tone, rain, crowd
    MAGIC = "magic"               # Sparkles, spells, tech
    MECHANICAL = "mechanical"     # Keyboard, mouse, gears
    NATURE = "nature"             # Wind, birds, water
    RETRO = "retro"               # 8-bit, chiptune
    CINEMATIC = "cinematic"       # Braams, risers, hits


class MusicGenre(Enum):
    """Music genres for background tracks."""
    LOFI = "lofi"
    SYNTHWAVE = "synthwave"
    AMBIENT = "ambient"
    CHIPTUNE = "chiptune"
    ORCHESTRAL = "orchestral"
    CORPORATE = "corporate"
    GAMING = "gaming"
    JAZZ = "jazz"
    PHONK = "phonk"
    DRUM_AND_BASS = "drum_and_bass"


@dataclass
class TTSConfig:
    """TTS generation configuration."""
    engine: TTSEngine = TTSEngine.XTTS_V2
    voice_id: str = "male_narrator_deep"
    reference_audio: Optional[str] = None  # For voice cloning
    language: str = "en"
    
    # Prosody
    speed: float = 1.0
    pitch: float = 0.0
    energy: float = 1.0
    emotion: str = "neutral"
    
    # Quality
    sample_rate: int = 22050
    output_format: str = "wav"
    
    # Engine-specific
    engine_params: Dict[str, Any] = field(default_factory=dict)


@dataclass
class SFXCue:
    """A single sound effect cue."""
    id: str
    category: SFXCategory
    name: str
    timestamp: float  # When to play (seconds from segment start)
    duration: float = 1.0
    volume: float = 1.0  # 0.0-1.0
    pitch: float = 1.0   # Pitch shift
    pan: float = 0.0     # -1.0 (left) to 1.0 (right)
    fade_in: float = 0.0
    fade_out: float = 0.0
    file_path: Optional[str] = None
    layer: int = 0  # Mixing layer


@dataclass
class MusicTrack:
    """Background music track."""
    id: str
    genre: MusicGenre
    mood: str  # calm, energetic, tense, sad, happy, mysterious
    file_path: str
    start_time: float = 0.0
    duration: Optional[float] = None  # None = full track
    volume: float = 0.3  # Background level
    fade_in: float = 2.0
    fade_out: float = 3.0
    loop: bool = True
    duck_under_voice: bool = True
    duck_amount: float = 0.3  # Reduce to 30% when voice plays


@dataclass
class AudioSegment:
    """Complete audio for a script segment."""
    segment_id: str
    script_text: str
    tts_config: TTSConfig
    sfx_cues: List[SFXCue] = field(default_factory=list)
    music_tracks: List[MusicTrack] = field(default_factory=list)
    
    # Output
    output_path: Optional[str] = None
    duration: float = 0.0
    
    # Mixing
    voice_volume: float = 1.0
    sfx_volume: float = 1.0
    music_volume: float = 1.0


@dataclass
class AudioJob:
    """Complete audio job for a video."""
    video_id: str
    segments: List[AudioSegment]
    output_dir: Path
    final_output: Optional[str] = None
    sample_rate: int = 48000
    bit_depth: int = 24
    normalize: bool = True
    target_lufs: float = -14.0  # YouTube standard


# Default SFX library mapping
DEFAULT_SFX_LIBRARY: Dict[str, Dict[str, Any]] = {
    # UI Sounds
    "click": {"category": SFXCategory.UI, "duration": 0.1, "volume": 0.6},
    "pop": {"category": SFXCategory.UI, "duration": 0.15, "volume": 0.5},
    "whoosh": {"category": SFXCategory.UI, "duration": 0.4, "volume": 0.7},
    "whoosh_fast": {"category": SFXCategory.UI, "duration": 0.2, "volume": 0.8},
    "swipe": {"category": SFXCategory.UI, "duration": 0.3, "volume": 0.5},
    "tap": {"category": SFXCategory.UI, "duration": 0.05, "volume": 0.4},
    "notification": {"category": SFXCategory.UI, "duration": 0.5, "volume": 0.6},
    "success_chime": {"category": SFXCategory.UI, "duration": 1.0, "volume": 0.7},
    "error_buzz": {"category": SFXCategory.UI, "duration": 0.5, "volume": 0.6},
    "checkbox_tick": {"category": SFXCategory.UI, "duration": 0.2, "volume": 0.5},
    
    # Transitions
    "transition_wipe": {"category": SFXCategory.TRANSITION, "duration": 0.5, "volume": 0.6},
    "transition_zoom": {"category": SFXCategory.TRANSITION, "duration": 0.4, "volume": 0.5},
    "transition_glitch": {"category": SFXCategory.TRANSITION, "duration": 0.3, "volume": 0.7},
    "scene_change": {"category": SFXCategory.TRANSITION, "duration": 0.6, "volume": 0.5},
    "flash_white": {"category": SFXCategory.TRANSITION, "duration": 0.1, "volume": 0.8},
    
    # Emotion
    "heartbeat": {"category": SFXCategory.EMOTION, "duration": 1.0, "volume": 0.4, "loop": True},
    "heartbeat_fast": {"category": SFXCategory.EMOTION, "duration": 0.5, "volume": 0.5, "loop": True},
    "gasp": {"category": SFXCategory.EMOTION, "duration": 0.5, "volume": 0.7},
    "sigh": {"category": SFXCategory.EMOTION, "duration": 1.0, "volume": 0.5},
    "breath_hold": {"category": SFXCategory.EMOTION, "duration": 2.0, "volume": 0.3},
    "laugh_short": {"category": SFXCategory.EMOTION, "duration": 0.5, "volume": 0.6},
    "giggle": {"category": SFXCategory.EMOTION, "duration": 0.8, "volume": 0.5},
    
    # Impact
    "punch": {"category": SFXCategory.IMPACT, "duration": 0.2, "volume": 0.8},
    "impact_heavy": {"category": SFXCategory.IMPACT, "duration": 0.3, "volume": 0.9},
    "crash": {"category": SFXCategory.IMPACT, "duration": 1.0, "volume": 0.7},
    "explosion": {"category": SFXCategory.IMPACT, "duration": 1.5, "volume": 0.8},
    "slam": {"category": SFXCategory.IMPACT, "duration": 0.3, "volume": 0.8},
    "thud": {"category": SFXCategory.IMPACT, "duration": 0.4, "volume": 0.6},
    
    # Ambient
    "room_tone": {"category": SFXCategory.AMBIENT, "duration": 30.0, "volume": 0.2, "loop": True},
    "office_ambient": {"category": SFXCategory.AMBIENT, "duration": 30.0, "volume": 0.15, "loop": True},
    "gaming_ambient": {"category": SFXCategory.AMBIENT, "duration": 30.0, "volume": 0.2, "loop": True},
    "rain": {"category": SFXCategory.AMBIENT, "duration": 30.0, "volume": 0.3, "loop": True},
    "wind": {"category": SFXCategory.AMBIENT, "duration": 30.0, "volume": 0.25, "loop": True},
    "crowd_murmur": {"category": SFXCategory.AMBIENT, "duration": 30.0, "volume": 0.2, "loop": True},
    
    # Magic/Tech
    "sparkle": {"category": SFXCategory.MAGIC, "duration": 0.5, "volume": 0.6},
    "magic_chime": {"category": SFXCategory.MAGIC, "duration": 1.0, "volume": 0.5},
    "tech_powerup": {"category": SFXCategory.MAGIC, "duration": 0.8, "volume": 0.7},
    "data_stream": {"category": SFXCategory.MAGIC, "duration": 2.0, "volume": 0.4, "loop": True},
    "hologram": {"category": SFXCategory.MAGIC, "duration": 0.5, "volume": 0.5},
    
    # Mechanical
    "keyboard_type": {"category": SFXCategory.MECHANICAL, "duration": 0.1, "volume": 0.3, "loop": True},
    "keyboard_enter": {"category": SFXCategory.MECHANICAL, "duration": 0.15, "volume": 0.5},
    "mouse_click": {"category": SFXCategory.MECHANICAL, "duration": 0.05, "volume": 0.4},
    "mechanical_switch": {"category": SFXCategory.MECHANICAL, "duration": 0.1, "volume": 0.5},
    "hard_drive": {"category": SFXCategory.MECHANICAL, "duration": 2.0, "volume": 0.2, "loop": True},
    "fan_spin": {"category": SFXCategory.MECHANICAL, "duration": 5.0, "volume": 0.15, "loop": True},
    
    # Nature
    "birds": {"category": SFXCategory.NATURE, "duration": 10.0, "volume": 0.3, "loop": True},
    "ocean": {"category": SFXCategory.NATURE, "duration": 30.0, "volume": 0.25, "loop": True},
    "forest": {"category": SFXCategory.NATURE, "duration": 30.0, "volume": 0.2, "loop": True},
    
    # Retro
    "coin": {"category": SFXCategory.RETRO, "duration": 0.2, "volume": 0.7},
    "jump": {"category": SFXCategory.RETRO, "duration": 0.15, "volume": 0.6},
    "powerup": {"category": SFXCategory.RETRO, "duration": 0.5, "volume": 0.7},
    "death": {"category": SFXCategory.RETRO, "duration": 0.5, "volume": 0.6},
    "level_up": {"category": SFXCategory.RETRO, "duration": 1.0, "volume": 0.8},
    "menu_navigate": {"category": SFXCategory.RETRO, "duration": 0.1, "volume": 0.5},
    
    # Cinematic
    "braam": {"category": SFXCategory.CINEMATIC, "duration": 2.0, "volume": 0.8},
    "riser": {"category": SFXCategory.CINEMATIC, "duration": 3.0, "volume": 0.7},
    "hit": {"category": SFXCategory.CINEMATIC, "duration": 0.5, "volume": 0.9},
    "drone_low": {"category": SFXCategory.CINEMATIC, "duration": 10.0, "volume": 0.3, "loop": True},
    "stinger": {"category": SFXCategory.CINEMATIC, "duration": 1.0, "volume": 0.8},
}


# Emotion to SFX mapping
EMOTION_SFX_MAP: Dict[str, List[str]] = {
    "excited": ["success_chime", "sparkle", "level_up"],
    "happy": ["sparkle", "magic_chime", "coin"],
    "sad": ["sigh", "heartbeat", "rain"],
    "angry": ["impact_heavy", "punch", "braam"],
    "fearful": ["heartbeat_fast", "breath_hold", "drone_low"],
    "surprised": ["gasp", "flash_white", "stinger"],
    "confident": ["success_chime", "whoosh", "braam"],
    "vulnerable": ["sigh", "heartbeat", "room_tone"],
    "teaching": ["tap", "checkbox_tick", "page_flip"],
    "storytelling": ["room_tone", "page_flip", "fireplace_crackle"],
    "analytical": ["keyboard_type", "data_stream", "tech_powerup"],
    "nostalgic": ["rain", "fireplace_crackle", "vinyl_crackle"],
    "determined": ["riser", "braam", "level_up"],
    "broken": ["heartbeat", "sigh", "silence"],
    "healing": ["birds", "ocean", "sparkle"],
    "systematic": ["checkbox_tick", "tap", "mechanical_switch"],
    "regretful": ["sigh", "heartbeat", "rain"],
    "driven": ["riser", "braam", "keyboard_type"],
    "humble": ["sigh", "tap", "room_tone"],
    "milestone": ["success_chime", "level_up", "braam", "coin"],
    "surreal": ["drone_low", "hologram", "data_stream"],
    "emphatic": ["hit", "braam", "stinger"],
    "encouraging": ["sparkle", "magic_chime", "success_chime"],
    "playful": ["pop", "coin", "jump", "giggle"],
    "engaging": ["notification", "sparkle", "whoosh"],
    "compassionate": ["heartbeat", "sigh", "sparkle"],
    "inviting": ["whoosh", "sparkle", "magic_chime"],
    "energetic": ["riser", "braam", "level_up", "coin"],
    "disciplined": ["tap", "checkbox_tick", "mechanical_switch"],
    "productive": ["keyboard_type", "tap", "success_chime"],
    "focused": ["keyboard_type", "data_stream", "hum"],
    "balanced": ["room_tone", "birds", "sigh"],
    "honest": ["room_tone", "sigh", "heartbeat"],
    "responsible": ["tap", "checkbox_tick", "mechanical_switch"],
    "business": ["cash_register", "contract_sign", "stamp"],
    "entrepreneurial": ["cash_register", "coin", "level_up"],
    "strategic": ["data_stream", "tech_powerup", "checkbox_tick"],
    "mentoring": ["sparkle", "magic_chime", "success_chime"],
    "sobering": ["heartbeat", "braam", "silence"],
    "helpful": ["sparkle", "magic_chime", "success_chime"],
    "raw": ["heartbeat", "breath_hold", "silence"],
    "learning": ["page_flip", "pen_tap", "sparkle"],
    "regretful": ["sigh", "heartbeat", "rain"],
    "broken": ["heartbeat", "sigh", "silence"],
    "healing": ["birds", "ocean", "sparkle"],
}


# TTS Engine implementations
class TTSEngineBase:
    """Base class for TTS engines."""
    
    def __init__(self, config: TTSConfig):
        self.config = config
    
    def synthesize(self, text: str, output_path: Path) -> Path:
        """Synthesize text to audio file."""
        raise NotImplementedError
    
    def check_available(self) -> bool:
        """Check if engine is available."""
        raise NotImplementedError
    
    def install(self) -> bool:
        """Install engine dependencies."""
        raise NotImplementedError


class XTTSEngine(TTSEngineBase):
    """Coqui XTTS v2 - Best for voice cloning."""
    
    def check_available(self) -> bool:
        try:
            import TTS
            return True
        except ImportError:
            return False
    
    def install(self) -> bool:
        try:
            subprocess.run(["pip", "install", "coqui-tts"], check=True)
            return True
        except subprocess.CalledProcessError:
            return False
    
    def synthesize(self, text: str, output_path: Path) -> Path:
        """Synthesize using XTTS v2."""
        from TTS.api import TTS
        
        tts = TTS("tts_models/multilingual/multi-dataset/xtts_v2", gpu=True)
        
        speaker_wav = self.config.reference_audio
        if not speaker_wav:
            # Use default speaker
            tts.tts_to_file(text=text, file_path=str(output_path), language=self.config.language)
        else:
            tts.tts_to_file(
                text=text,
                file_path=str(output_path),
                speaker_wav=speaker_wav,
                language=self.config.language,
                speed=self.config.speed,
            )
        
        return output_path


class EdgeTTSEngine(TTSEngineBase):
    """Microsoft Edge TTS - Free, high quality, no GPU needed."""
    
    def check_available(self) -> bool:
        try:
            import edge_tts
            return True
        except ImportError:
            return False
    
    def install(self) -> bool:
        try:
            subprocess.run(["pip", "install", "edge-tts"], check=True)
            return True
        except subprocess.CalledProcessError:
            return False
    
    def synthesize(self, text: str, output_path: Path) -> Path:
        """Synthesize using Edge TTS."""
        import asyncio
        import edge_tts
        
        # Voice mapping
        voice_map = {
            "male_narrator_deep": "en-US-GuyNeural",
            "male_narrator_neutral": "en-US-ChristopherNeural",
            "female_narrator_warm": "en-US-JennyNeural",
            "female_narrator_energetic": "en-US-AriaNeural",
        }
        
        voice = voice_map.get(self.config.voice_id, "en-US-GuyNeural")
        
        # Build SSML for prosody control
        ssml = f'''
        <speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="en-US">
            <voice name="{voice}">
                <prosody rate="{self.config.speed:.1f}" pitch="{self.config.pitch:+.1f}st" volume="{self.config.energy:.1f}">
                    {text}
                </prosody>
            </voice>
        </speak>
        '''
        
        # edge-tts always outputs MP3 — save to temp mp3 then convert to WAV 48k
        tmp_mp3 = output_path.with_suffix(".tmp.mp3")

        async def _synthesize():
            communicate = edge_tts.Communicate(text, voice, rate=f"{int((self.config.speed - 1.0) * 100):+d}%")
            await communicate.save(str(tmp_mp3))
        
        # Jupyter/Colab has a running event loop - use nest_asyncio if available
        try:
            import nest_asyncio
            nest_asyncio.apply()
            asyncio.run(_synthesize())
        except RuntimeError:
            # Fallback: run in new thread with fresh loop
            import threading
            t = threading.Thread(target=lambda: asyncio.run(_synthesize()))
            t.start()
            t.join()

        if not tmp_mp3.exists() or tmp_mp3.stat().st_size == 0:
            raise RuntimeError(f"EdgeTTS produced no audio for: {text[:50]}...")

        # Convert MP3 -> WAV 48k mono (consistent format for concat/mix)
        conv = subprocess.run(
            ["ffmpeg", "-y", "-i", str(tmp_mp3),
             "-ar", "48000", "-ac", "1", "-c:a", "pcm_s16le",
             str(output_path)],
            capture_output=True, text=True
        )
        tmp_mp3.unlink(missing_ok=True)
        if conv.returncode != 0:
            raise RuntimeError(f"EdgeTTS WAV conversion failed: {conv.stderr}")
        return output_path


class PiperEngine(TTSEngineBase):
    """Piper TTS - Fast, local, good quality."""
    
    def check_available(self) -> bool:
        try:
            import piper
            return True
        except ImportError:
            # Check binary
            return Path("piper/piper.exe").exists() or Path("piper/piper").exists()
    
    def install(self) -> bool:
        try:
            subprocess.run(["pip", "install", "piper-tts"], check=True)
            return True
        except subprocess.CalledProcessError:
            return False
    
    def synthesize(self, text: str, output_path: Path) -> Path:
        """Synthesize using Piper."""
        import piper
        
        voice_model = self.config.engine_params.get("voice_model", "en_US-lessac-medium")
        
        voice = piper.PiperVoice.load(voice_model)
        with open(output_path, "wb") as f:
            voice.synthesize(text, f, 
                           length_scale=1.0/self.config.speed,
                           noise_scale=0.667,
                           noise_w=0.8)
        return output_path


class BarkEngine(TTSEngineBase):
    """Suno Bark - Expressive, emotional."""
    
    def check_available(self) -> bool:
        try:
            import bark
            return True
        except ImportError:
            return False
    
    def install(self) -> bool:
        try:
            subprocess.run(["pip", "install", "bark"], check=True)
            return True
        except subprocess.CalledProcessError:
            return False
    
    def synthesize(self, text: str, output_path: Path) -> Path:
        """Synthesize using Bark."""
        from bark import generate_audio, SAMPLE_RATE
        import scipy.io.wavfile as wavfile
        import torch
        
        # Voice preset
        voice_preset = self.config.engine_params.get("voice_preset", "v2/en_speaker_6")
        
        # Generate
        audio_array = generate_audio(text, history_prompt=voice_preset)
        
        # Save
        wavfile.write(str(output_path), SAMPLE_RATE, audio_array)
        return output_path


# Engine registry
TTS_ENGINE_REGISTRY: Dict[TTSEngine, type] = {
    TTSEngine.XTTS_V2: XTTSEngine,
    TTSEngine.EDGE_TTS: EdgeTTSEngine,
    TTSEngine.PIPER: PiperEngine,
    TTSEngine.BARK: BarkEngine,
    TTSEngine.KOKORO: PiperEngine,  # Fallback to Piper for now
}


def get_tts_engine(engine: TTSEngine, config: TTSConfig) -> TTSEngineBase:
    """Get TTS engine instance."""
    engine_class = TTS_ENGINE_REGISTRY.get(engine)
    if not engine_class:
        raise ValueError(f"No implementation for TTS engine: {engine}")
    return engine_class(config)


# Audio processing utilities
def mix_audio_segments(
    segments: List[AudioSegment],
    output_path: Path,
    sample_rate: int = 48000,
    target_lufs: float = -14.0,
) -> Path:
    """Mix all audio segments into final track."""
    import ffmpeg
    
    # Build filter complex for mixing
    # This is a simplified version - real implementation would be more complex
    inputs = []
    filter_parts = []
    
    for i, seg in enumerate(segments):
        if seg.output_path and Path(seg.output_path).exists():
            inputs.append(ffmpeg.input(seg.output_path))
            filter_parts.append(f"[{i}:a]volume={seg.voice_volume}[v{i}]")
            
            # Add SFX
            for j, sfx in enumerate(seg.sfx_cues):
                if sfx.file_path and Path(sfx.file_path).exists():
                    sfx_input = ffmpeg.input(sfx.file_path)
                    inputs.append(sfx_input)
                    idx = len(inputs) - 1
                    filter_parts.append(
                        f"[{idx}:a]volume={sfx.volume},adelay={int(sfx.timestamp*1000)}|{int(sfx.timestamp*1000)}[sfx{i}_{j}]"
                    )
            
            # Add music
            for j, music in enumerate(seg.music_tracks):
                if music.file_path and Path(music.file_path).exists():
                    music_input = ffmpeg.input(music.file_path, t=music.duration or 0, ss=music.start_time)
                    inputs.append(music_input)
                    idx = len(inputs) - 1
                    filter_parts.append(
                        f"[{idx}:a]volume={music.volume},afade=t=in:st=0:d={music.fade_in},afade=t=out:st={music.duration or 0 - music.fade_out}:d={music.fade_out}[music{i}_{j}]"
                    )
    
    # Mix all
    all_labels = []
    for i in range(len(segments)):
        all_labels.append(f"[v{i}]")
        # Add SFX and music labels...
    
    # This is complex - use ffmpeg-python for real implementation
    # For now, return placeholder
    return output_path


def concatenate_audio(audio_paths: List[Path], output_path: Path) -> Path:
    """Concatenate multiple audio files — re-encode to consistent WAV 48k mono."""
    valid = [p for p in audio_paths if p.exists() and p.stat().st_size > 0]
    if not valid:
        raise RuntimeError("No valid audio segments to concatenate")
    
    concat_file = output_path.parent / "concat_list.txt"
    with open(concat_file, "w") as f:
        for p in valid:
            f.write(f"file '{p.absolute()}'\n")
    
    cmd = [
        "ffmpeg", "-y", "-f", "concat", "-safe", "0",
        "-i", str(concat_file),
        "-ar", "48000", "-ac", "1", "-c:a", "pcm_s16le",
        str(output_path)
    ]
    result = subprocess.run(cmd, capture_output=True, text=True)
    concat_file.unlink(missing_ok=True)
    if result.returncode != 0:
        raise RuntimeError(f"Audio concatenation failed: {result.stderr}")
    return output_path


def normalize_audio(input_path: Path, output_path: Path, target_lufs: float = -14.0) -> Path:
    """Normalize audio to target LUFS (YouTube standard -14 LUFS)."""
    if not input_path.exists() or input_path.stat().st_size == 0:
        raise RuntimeError(f"Normalize: input audio missing or empty: {input_path}")
    
    cmd = [
        "ffmpeg", "-y", "-i", str(input_path),
        "-af", f"loudnorm=I={target_lufs}:TP=-1.5:LRA=11:print_format=json",
        "-ar", "48000", "-ac", "1", "-c:a", "pcm_s16le",
        str(output_path)
    ]
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        raise RuntimeError(f"Audio normalization failed: {result.stderr}")
    return output_path


def get_audio_duration(audio_path: Path) -> float:
    """Get audio duration in seconds using ffprobe (no ffmpeg-python needed)."""
    if not audio_path.exists():
        return 0.0
    result = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=noprint_wrappers=1:nokey=1", str(audio_path)],
        capture_output=True, text=True
    )
    try:
        return float(result.stdout.strip())
    except ValueError:
        return 0.0


# SFX generator helpers
def create_sfx_cue(
    name: str,
    timestamp: float,
    volume: float = 1.0,
    layer: int = 0,
    **kwargs
) -> SFXCue:
    """Create SFX cue from library defaults."""
    defaults = DEFAULT_SFX_LIBRARY.get(name, {})
    
    return SFXCue(
        id=f"{name}_{timestamp}",
        category=defaults.get("category", SFXCategory.UI),
        name=name,
        timestamp=timestamp,
        duration=defaults.get("duration", 1.0),
        volume=volume * defaults.get("volume", 1.0),
        layer=layer,
        **kwargs
    )


def create_emotion_sfx(emotion: str, timestamp: float, intensity: float = 1.0) -> List[SFXCue]:
    """Create SFX cues for an emotion."""
    sfx_names = EMOTION_SFX_MAP.get(emotion, ["room_tone"])
    cues = []
    for i, name in enumerate(sfx_names):
        cue = create_sfx_cue(
            name=name,
            timestamp=timestamp + i * 0.1,  # Stagger slightly
            volume=intensity * (0.8 if i > 0 else 1.0),
            layer=i,
        )
        cues.append(cue)
    return cues


__all__ = [
    "TTSEngine",
    "SFXCategory",
    "MusicGenre",
    "TTSConfig",
    "SFXCue",
    "MusicTrack",
    "AudioSegment",
    "AudioJob",
    "DEFAULT_SFX_LIBRARY",
    "EMOTION_SFX_MAP",
    "TTSEngineBase",
    "XTTSEngine",
    "EdgeTTSEngine",
    "PiperEngine",
    "BarkEngine",
    "TTS_ENGINE_REGISTRY",
    "get_tts_engine",
    "mix_audio_segments",
    "normalize_audio",
    "generate_silence",
    "get_audio_duration",
    "concatenate_audio",
    "create_sfx_cue",
    "create_emotion_sfx",
]