"""
Animation System
Multi-style animation generation with consistent character identity
"""

from dataclasses import dataclass, field
from typing import Dict, List, Optional, Any, Callable
from enum import Enum
from pathlib import Path
import json
import subprocess


class AnimationStyle(Enum):
    """Supported animation styles."""
    # Stickman styles
    STICKMAN_MINIMAL = "stickman_minimal"
    STICKMAN_PIXEL = "stickman_pixel"
    STICKMAN_MEME = "stickman_meme"
    STICKMAN_GHIBLI = "stickman_ghibli"
    STICKMAN_ANIME = "stickman_anime"
    
    # Synctoon (2D anime)
    SYNCTOON_DEFAULT = "synctoon_default"
    SYNCTOON_CINEMATIC = "synctoon_cinematic"
    SYNCTOON_CHIBI = "synctoon_chibi"
    
    # Anime styles
    ANIME_CINEMATIC = "anime_cinematic"
    ANIME_SLICE_OF_LIFE = "anime_slice_of_life"
    ANIME_ACTION = "anime_action"
    
    # Manim (educational/math)
    MANIM_EDU = "manim_edu"
    MANIM_3D = "manim_3d"
    
    # AnimateDiff (AI video)
    ANIMATEDIFF_DEFAULT = "animatediff_default"
    ANIMATEDIFF_REALISTIC = "animatediff_realistic"
    ANIMATEDIFF_STYLIZED = "animatediff_stylized"
    
    # Live2D (VTuber style)
    LIVE2D_DEFAULT = "live2d_default"
    
    # ComfyUI workflows
    COMFYUI_STORYBOARD = "comfyui_storyboard"
    COMFYUI_CONSISTENT = "comfyui_consistent"


class AnimationBackend(Enum):
    """Backend engines for each style."""
    STICKMAN_VIDEO_DIRECTOR = "stickman_video_director"  # Python/manim-based
    SYNCTOON = "synctoon"  # Python/onnx
    MANIM = "manim"  # Python
    COMFYUI = "comfyui"  # Python/ComfyUI
    ANIMATEDIFF = "animatediff"  # Python/diffusers
    LIVE2D = "live2d"  # Web/Cubism
    BLENDER = "blender"  # Python/Blender
    CUSTOM = "custom"


@dataclass
class StyleConfig:
    """Configuration for an animation style."""
    style: AnimationStyle
    backend: AnimationBackend
    
    # Visual parameters
    fps: int = 30
    resolution: tuple = (1920, 1080)
    aspect_ratio: str = "16:9"
    
    # Character consistency
    character_lora_path: Optional[str] = None
    character_embedding_path: Optional[str] = None
    ip_adapter_image: Optional[str] = None
    
    # Style-specific parameters
    params: Dict[str, Any] = field(default_factory=dict)
    
    # Prompt templates (for AI styles)
    positive_prompt_template: str = ""
    negative_prompt_template: str = ""
    
    # Generation settings
    steps: int = 20
    cfg_scale: float = 7.0
    seed: int = -1
    
    # Post-processing
    upscale: bool = False
    upscale_model: str = "4x_AnimeSharp"
    interpolate_fps: Optional[int] = None  # RIFE interpolation
    
    # Audio sync
    lip_sync: bool = True
    lip_sync_model: str = "wav2lip"  # wav2lip, sadtalker, live2d
    
    def to_dict(self) -> dict:
        d = self.__dict__.copy()
        d["style"] = self.style.value
        d["backend"] = self.backend.value
        d["resolution"] = list(self.resolution)
        return d
    
    @classmethod
    def from_dict(cls, data: dict) -> "StyleConfig":
        data = data.copy()
        data["style"] = AnimationStyle(data["style"])
        data["backend"] = AnimationBackend(data["backend"])
        data["resolution"] = tuple(data["resolution"])
        return cls(**data)


@dataclass
class AnimationSegment:
    """A single animation segment to generate."""
    id: str
    script_segment_id: str
    character_ids: List[str]
    location: str
    emotion: str
    duration_sec: float
    
    # Visual direction
    camera_angle: str = "medium_shot"  # wide, medium, close_up, extreme_close_up
    camera_movement: str = "static"  # static, pan_left, pan_right, zoom_in, zoom_out, shake
    background: str = "default"
    lighting: str = "neutral"  # neutral, warm, cool, dramatic, dark
    props: List[str] = field(default_factory=list)
    effects: List[str] = field(default_factory=list)
    
    # Animation prompts (for AI styles)
    positive_prompt: str = ""
    negative_prompt: str = ""
    
    # Reference images for consistency
    reference_images: List[str] = field(default_factory=list)
    
    # Lip sync
    audio_path: Optional[str] = None
    lip_sync: bool = True
    
    # Output
    output_path: Optional[str] = None


@dataclass
class AnimationJob:
    """Complete animation job for a video."""
    video_id: str
    title: str
    style: AnimationStyle
    style_config: StyleConfig
    segments: List[AnimationSegment]
    characters: Dict[str, Any]  # Character objects
    total_duration: float
    output_dir: Path
    metadata: Dict[str, Any] = field(default_factory=dict)


# Default style configurations
DEFAULT_STYLE_CONFIGS: Dict[AnimationStyle, StyleConfig] = {
    AnimationStyle.STICKMAN_MINIMAL: StyleConfig(
        style=AnimationStyle.STICKMAN_MINIMAL,
        backend=AnimationBackend.STICKMAN_VIDEO_DIRECTOR,
        fps=30,
        resolution=(1920, 1080),
        params={
            "line_width": 2.5,
            "color_scheme": "monochrome_accent",
            "accent_color": "#89B4FA",
            "background_style": "minimal",
            "character_thickness": 1.5,
            "joint_style": "round",
            "shadow": False,
        },
        positive_prompt_template="minimal stick figure animation, clean lines, {character} {action}, {emotion}, {location}, simple background, flat colors",
        negative_prompt_template="complex, detailed, realistic, 3d, shading, gradient, noise, watermark, text",
    ),
    
    AnimationStyle.STICKMAN_PIXEL: StyleConfig(
        style=AnimationStyle.STICKMAN_PIXEL,
        backend=AnimationBackend.STICKMAN_VIDEO_DIRECTOR,
        fps=30,
        resolution=(1920, 1080),
        params={
            "pixel_size": 4,
            "palette": "gameboy",  # gameboy, nes, pico8, c64
            "dithering": True,
            "scanlines": True,
            "crt_effect": True,
            "character_scale": 16,
        },
        positive_prompt_template="pixel art stick figure, {palette} palette, {character} {action}, {emotion}, {location}, retro gaming aesthetic",
        negative_prompt_template="smooth, anti-aliased, high-res, modern, 3d, realistic, gradient",
    ),
    
    AnimationStyle.STICKMAN_GHIBLI: StyleConfig(
        style=AnimationStyle.STICKMAN_GHIBLI,
        backend=AnimationBackend.STICKMAN_VIDEO_DIRECTOR,
        fps=24,
        resolution=(1920, 1080),
        params={
            "line_width": 1.5,
            "color_scheme": "ghibli_pastel",
            "watercolor_background": True,
            "soft_shadows": True,
            "wind_effect": True,
            "particle_dust": True,
            "expressiveness": 1.3,
        },
        positive_prompt_template="Studio Ghibli style, hand-drawn animation, {character} {action}, {emotion}, {location}, watercolor background, soft lighting, whimsical, detailed nature",
        negative_prompt_template="digital, vector, flat, corporate, minimal, stick figure, low quality, ugly, deformed",
    ),
    
    AnimationStyle.STICKMAN_ANIME: StyleConfig(
        style=AnimationStyle.STICKMAN_ANIME,
        backend=AnimationBackend.STICKMAN_VIDEO_DIRECTOR,
        fps=24,
        resolution=(1920, 1080),
        params={
            "line_width": 2.0,
            "color_scheme": "anime_cel",
            "speed_lines": True,
            "impact_frames": True,
            "dramatic_lighting": True,
            "chibi_mode": False,
            "expressiveness": 1.5,
        },
        positive_prompt_template="anime style, cel shaded, {character} {action}, {emotion}, {location}, dramatic lighting, speed lines, high quality animation",
        negative_prompt_template="3d, realistic, western cartoon, low quality, distorted, bad anatomy",
    ),
    
    AnimationStyle.STICKMAN_MEME: StyleConfig(
        style=AnimationStyle.STICKMAN_MEME,
        backend=AnimationBackend.STICKMAN_VIDEO_DIRECTOR,
        fps=30,
        resolution=(1080, 1920),  # Vertical for Shorts
        aspect_ratio="9:16",
        params={
            "line_width": 3.0,
            "color_scheme": "high_contrast",
            "text_overlays": True,
            "meme_faces": True,
            "exaggerated_expressions": True,
            "fast_cuts": True,
            "zoom_punch": True,
        },
        positive_prompt_template="meme stick figure, exaggerated expression, {character} {action}, {emotion}, impact font text, high contrast, viral meme style",
        negative_prompt_template="serious, realistic, subtle, cinematic, slow, professional",
    ),
    
    AnimationStyle.SYNCTOON_DEFAULT: StyleConfig(
        style=AnimationStyle.SYNCTOON_DEFAULT,
        backend=AnimationBackend.SYNCTOON,
        fps=24,
        resolution=(1920, 1080),
        params={
            "model": "synctoon_v2",
            "line_art_weight": 1.0,
            "color_weight": 1.0,
            "shading": "cel",
            "background_detail": "medium",
            "character_consistency": "high",
        },
        character_lora_path="models/synctoon/character_lora.safetensors",
        positive_prompt_template="anime keyframe, {character} {action}, {emotion}, {location}, clean lineart, flat colors, cel shading",
        negative_prompt_template="sketch, rough, unfinished, 3d, realistic, photograph, watermark, text, blurry",
    ),
    
    AnimationStyle.SYNCTOON_CINEMATIC: StyleConfig(
        style=AnimationStyle.SYNCTOON_CINEMATIC,
        backend=AnimationBackend.SYNCTOON,
        fps=24,
        resolution=(1920, 1080),
        params={
            "model": "synctoon_v2",
            "line_art_weight": 0.8,
            "color_weight": 1.2,
            "shading": "soft",
            "background_detail": "high",
            "cinematic_lighting": True,
            "depth_of_field": True,
            "character_consistency": "high",
        },
        character_lora_path="models/synctoon/character_lora.safetensors",
        positive_prompt_template="cinematic anime keyframe, {character} {action}, {emotion}, {location}, detailed background, cinematic lighting, depth of field, 8k",
        negative_prompt_template="flat, simple, low detail, sketch, 3d, realistic, photograph, watermark",
    ),
    
    AnimationStyle.SYNCTOON_CHIBI: StyleConfig(
        style=AnimationStyle.SYNCTOON_CHIBI,
        backend=AnimationBackend.SYNCTOON,
        fps=24,
        resolution=(1080, 1920),
        aspect_ratio="9:16",
        params={
            "model": "synctoon_v2",
            "chibi_mode": True,
            "head_body_ratio": 1.3,
            "expressiveness": 1.5,
            "cute_factor": 1.2,
        },
        character_lora_path="models/synctoon/character_lora.safetensors",
        positive_prompt_template="chibi anime, {character} {action}, {emotion}, {location}, big head, cute, expressive, colorful",
        negative_prompt_template="realistic, proportionate, serious, dark, gritty, 3d",
    ),
    
    AnimationStyle.ANIME_CINEMATIC: StyleConfig(
        style=AnimationStyle.ANIME_CINEMATIC,
        backend=AnimationBackend.COMFYUI,
        fps=24,
        resolution=(1920, 1080),
        params={
            "workflow": "anime_cinematic.json",
            "sampler": "euler_ancestral",
            "denoise": 0.6,
        },
        character_lora_path="models/anime/character_lora.safetensors",
        ip_adapter_image="assets/characters/alex_reference.png",
        positive_prompt_template="masterpiece, best quality, anime cinematic, {character} {action}, {emotion}, {location}, detailed eyes, cinematic lighting, volumetric, 8k, film grain",
        negative_prompt_template="low quality, worst quality, bad anatomy, bad hands, text, watermark, signature, blurry, lowres, 3d, cgi, realistic photograph",
        steps=28,
        cfg_scale=7.0,
        upscale=True,
        upscale_model="4x_AnimeSharp",
        interpolate_fps=48,
    ),
    
    AnimationStyle.ANIMATEDIFF_DEFAULT: StyleConfig(
        style=AnimationStyle.ANIMATEDIFF_DEFAULT,
        backend=AnimationBackend.ANIMATEDIFF,
        fps=16,  # AnimateDiff native
        resolution=(512, 512),
        params={
            "model": "animatediff_sd15_v3",
            "motion_module": "mm_sd_v15_v3.ckpt",
            "context_frames": 16,
            "stride": 1,
            "loop": False,
        },
        character_lora_path="models/animatediff/character_lora.safetensors",
        ip_adapter_image="assets/characters/alex_reference.png",
        positive_prompt_template="{character} {action}, {emotion}, {location}, best quality, consistent character",
        negative_prompt_template="flickering, morphing, inconsistent, distorted, bad quality, blurry",
        steps=25,
        cfg_scale=7.5,
        seed=42,
        interpolate_fps=30,  # RIFE to 30fps
    ),
    
    AnimationStyle.MANIM_EDU: StyleConfig(
        style=AnimationStyle.MANIM_EDU,
        backend=AnimationBackend.MANIM,
        fps=60,
        resolution=(1920, 1080),
        params={
            "quality": "high_quality",
            "renderer": "cairo",
            "text_font": "JetBrains Mono",
            "math_font": "Latin Modern Math",
            "color_scheme": "catppuccin_mocha",
            "animation_style": "explanatory",
        },
        positive_prompt_template="",  # Not used for Manim
        negative_prompt_template="",
    ),
    
    AnimationStyle.LIVE2D_DEFAULT: StyleConfig(
        style=AnimationStyle.LIVE2D_DEFAULT,
        backend=AnimationBackend.LIVE2D,
        fps=30,
        resolution=(1920, 1080),
        params={
            "model_path": "assets/live2d/alex.model3.json",
            "physics": True,
            "eye_blink": True,
            "breathing": True,
            "lip_sync": "wav2lip",
            "expressions": ["neutral", "happy", "sad", "surprised", "angry", "thinking"],
        },
        lip_sync=True,
        lip_sync_model="wav2lip",
    ),
}


class AnimationEngine:
    """Base class for animation backends."""
    
    def __init__(self, style_config: StyleConfig):
        self.style_config = style_config
        self.temp_dir = Path("temp/animation")
        self.temp_dir.mkdir(parents=True, exist_ok=True)
    
    def generate(self, job: AnimationJob) -> List[Path]:
        """Generate animation for all segments. Returns list of output video paths."""
        raise NotImplementedError
    
    def generate_segment(self, segment: AnimationSegment, character_data: Dict) -> Path:
        """Generate a single segment. Returns output video path."""
        raise NotImplementedError
    
    def check_dependencies(self) -> bool:
        """Check if backend dependencies are installed."""
        raise NotImplementedError
    
    def install_dependencies(self) -> bool:
        """Install backend dependencies."""
        raise NotImplementedError


class StickmanVideoDirectorEngine(AnimationEngine):
    """Stickman Video Director backend (manim-based stickman animation)."""
    
    def check_dependencies(self) -> bool:
        try:
            import manim
            import numpy as np
            return True
        except ImportError:
            return False
    
    def install_dependencies(self) -> bool:
        try:
            subprocess.run(["pip", "install", "manim", "numpy", "opencv-python"], check=True)
            return True
        except subprocess.CalledProcessError:
            return False
    
    def generate_segment(self, segment: AnimationSegment, character_data: Dict) -> Path:
        """Generate stickman animation using manim."""
        output_path = self.temp_dir / f"{segment.id}.mp4"
        
        # Generate manim scene code
        scene_code = self._generate_manim_scene(segment, character_data)
        
        # Write scene file
        scene_filename = f"{segment.id}_scene.py"
        scene_file = self.temp_dir / scene_filename
        scene_file.write_text(scene_code)
        
        # Run manim - use filename only since we're in cwd
        cmd = [
            "manim", "-qh", "--fps", str(self.style_config.fps),
            "-o", segment.id + ".mp4",
            scene_filename, "StickmanScene"
        ]
        
        try:
            subprocess.run(cmd, cwd=self.temp_dir, check=True, capture_output=True, text=True)
            # Move output - manim outputs to media/videos/{scene_file}/1080p60/StickmanScene.mp4
            import shutil
            manim_output = self.temp_dir / "media" / "videos" / f"{segment.id}_scene" / "1080p60" / "StickmanScene.mp4"
            if not manim_output.exists():
                # Try alternative quality folders
                for quality in ["720p30", "480p15", "1440p60", "2160p60"]:
                    alt = self.temp_dir / "media" / "videos" / f"{segment.id}_scene" / quality / "StickmanScene.mp4"
                    if alt.exists():
                        manim_output = alt
                        break
            if manim_output.exists():
                shutil.move(str(manim_output), str(output_path))
            else:
                print(f"Manim output not found, creating placeholder")
                self._create_placeholder(output_path, segment)
        except subprocess.CalledProcessError as e:
            print(f"Manim generation failed: {e.stderr}")
            # Create placeholder
            self._create_placeholder(output_path, segment)
        except Exception as e:
            print(f"Manim generation error: {e}")
            self._create_placeholder(output_path, segment)
        
        # Final verification - ensure we always return a valid video file
        if not output_path.exists() or output_path.stat().st_size == 0:
            print(f"Output missing or empty, forcing placeholder creation")
            try:
                self._create_placeholder(output_path, segment)
            except Exception as e:
                print(f"Placeholder creation failed: {e}")
                # Last resort: create minimal black video
                self._create_minimal_video(output_path, segment.duration_sec)
        
        return output_path

    def _create_minimal_video(self, output_path: Path, duration: float) -> None:
        """Absolute last resort - create minimal valid video."""
        cmd = [
            "ffmpeg", "-y", "-f", "lavfi", "-i",
            f"color=c=black:size={self.style_config.resolution[0]}x{self.style_config.resolution[1]}:duration={duration}",
            "-c:v", "libx264", "-pix_fmt", "yuv420p", "-t", str(duration), str(output_path)
        ]
        subprocess.run(cmd, capture_output=True, text=True)

    def _create_placeholder(self, output_path: Path, segment: AnimationSegment) -> None:
        """Create a simple placeholder video using ffmpeg when manim fails."""
        # Simple color video without text overlay (no font dependency)
        # Use named color "darkblue" instead of hex to avoid ffmpeg color parsing issues
        cmd = [
            "ffmpeg", "-y", "-f", "lavfi", "-i",
            f"color=c=darkblue:size={self.style_config.resolution[0]}x{self.style_config.resolution[1]}:duration={segment.duration_sec}:rate={self.style_config.fps}",
            "-c:v", "libx264", "-pix_fmt", "yuv420p", "-t", str(segment.duration_sec), str(output_path)
        ]
        result = subprocess.run(cmd, capture_output=True, text=True)
        if result.returncode != 0:
            print(f"FFmpeg placeholder failed: {result.stderr}")
            # Ultra-minimal fallback: black video
            fallback_cmd = [
                "ffmpeg", "-y", "-f", "lavfi", "-i",
                f"color=c=black:size={self.style_config.resolution[0]}x{self.style_config.resolution[1]}:duration={segment.duration_sec}",
                "-c:v", "libx264", "-pix_fmt", "yuv420p", "-t", str(segment.duration_sec), str(output_path)
            ]
            subprocess.run(fallback_cmd, capture_output=True, text=True)
        # Verify file was created
        if not output_path.exists() or output_path.stat().st_size == 0:
            raise RuntimeError(f"Failed to create placeholder video at {output_path}")

    def _generate_manim_scene(self, segment: AnimationSegment, character_data: Dict) -> str:
        """Generate manim scene code for stickman animation."""
        params = self.style_config.params
        char = character_data.get(segment.character_ids[0], {}) if segment.character_ids else {}
        
        return f'''
from manim import *
import numpy as np

class StickmanScene(Scene):
    def construct(self):
        # Config
        self.camera.background_color = "{params.get('background_color', '#1E1E2E')}"
        line_width = {params.get('line_width', 2.5)}
        accent = "{params.get('accent_color', '#89B4FA')}"
        
        # Create stickman
        stickman = self.create_stickman(
            emotion="{segment.emotion}",
            action="{segment.positive_prompt.split('{action}')[-1].split('{')[0] if '{action}' in segment.positive_prompt else 'idle'}",
            color=accent,
            line_width=line_width,
        )
        
        # Position
        stickman.move_to(ORIGIN)
        self.add(stickman)
        
        # Animate based on action
        self.animate_action(stickman, "{segment.positive_prompt}")
        
        # Hold
        self.wait({segment.duration_sec})
    
    def create_stickman(self, emotion, action, color, line_width):
        """Create a stickman figure."""
        parts = VGroup()
        
        # Head
        head = Circle(radius=0.4, color=color, stroke_width=line_width)
        parts.add(head)
        
        # Body
        body = Line(ORIGIN, DOWN * 1.2, color=color, stroke_width=line_width)
        body.next_to(head, DOWN, buff=0)
        parts.add(body)
        
        # Arms
        left_arm = Line(body.get_start(), body.get_start() + LEFT * 0.7 + DOWN * 0.5, color=color, stroke_width=line_width)
        right_arm = Line(body.get_start(), body.get_start() + RIGHT * 0.7 + DOWN * 0.5, color=color, stroke_width=line_width)
        parts.add(left_arm, right_arm)
        
        # Legs
        left_leg = Line(body.get_end(), body.get_end() + LEFT * 0.4 + DOWN * 0.8, color=color, stroke_width=line_width)
        right_leg = Line(body.get_end(), body.get_end() + RIGHT * 0.4 + DOWN * 0.8, color=color, stroke_width=line_width)
        parts.add(left_leg, right_leg)
        
        # Expression based on emotion
        self.add_expression(parts, emotion, color, line_width)
        
        return parts
    
    def add_expression(self, parts, emotion, color, line_width):
        """Add facial expression."""
        head = parts[0]
        center = head.get_center()
        
        if emotion in ["happy", "excited", "confident"]:
            # Smile
            smile = Arc(radius=0.15, start_angle=0, angle=PI, color=color, stroke_width=line_width)
            smile.move_to(center + DOWN * 0.1)
            parts.add(smile)
            # Eyes
            left_eye = Dot(center + LEFT * 0.12 + UP * 0.05, color=color, radius=0.04)
            right_eye = Dot(center + RIGHT * 0.12 + UP * 0.05, color=color, radius=0.04)
            parts.add(left_eye, right_eye)
        elif emotion in ["sad", "vulnerable", "broken"]:
            # Frown
            frown = Arc(radius=0.15, start_angle=PI, angle=PI, color=color, stroke_width=line_width)
            frown.move_to(center + DOWN * 0.1)
            parts.add(frown)
            # Eyes down
            left_eye = Dot(center + LEFT * 0.12 + DOWN * 0.05, color=color, radius=0.04)
            right_eye = Dot(center + RIGHT * 0.12 + DOWN * 0.05, color=color, radius=0.04)
            parts.add(left_eye, right_eye)
        elif emotion in ["surprised", "disbelief"]:
            # O mouth
            mouth = Circle(radius=0.08, color=color, stroke_width=line_width)
            mouth.move_to(center + DOWN * 0.15)
            parts.add(mouth)
            # Wide eyes
            left_eye = Circle(radius=0.06, color=color, stroke_width=line_width)
            left_eye.move_to(center + LEFT * 0.12 + UP * 0.05)
            right_eye = Circle(radius=0.06, color=color, stroke_width=line_width)
            right_eye.move_to(center + RIGHT * 0.12 + UP * 0.05)
            parts.add(left_eye, right_eye)
        else:
            # Neutral
            left_eye = Dot(center + LEFT * 0.12 + UP * 0.02, color=color, radius=0.03)
            right_eye = Dot(center + RIGHT * 0.12 + UP * 0.02, color=color, radius=0.03)
            mouth = Line(center + LEFT * 0.08 + DOWN * 0.1, center + RIGHT * 0.08 + DOWN * 0.1, color=color, stroke_width=line_width)
            parts.add(left_eye, right_eye, mouth)
        
        return parts
    
    def animate_action(self, stickman, prompt):
        """Animate based on prompt."""
        # Simple breathing idle
        def breathe(mob, dt):
            mob[0].scale(1 + 0.02 * np.sin(self.time * 3))
        
        stickman.add_updater(breathe)
'''


class SynctoonEngine(AnimationEngine):
    """Synctoon backend for 2D anime-style animation."""
    
    def check_dependencies(self) -> bool:
        try:
            import onnxruntime
            import cv2
            return True
        except ImportError:
            return False
    
    def install_dependencies(self) -> bool:
        try:
            subprocess.run(["pip", "install", "onnxruntime", "opencv-python", "pillow", "numpy"], check=True)
            return True
        except subprocess.CalledProcessError:
            return False
    
    def generate_segment(self, segment: AnimationSegment, character_data: Dict) -> Path:
        """Generate using Synctoon ONNX models."""
        output_path = self.temp_dir / f"{segment.id}.mp4"
        
        # Placeholder - would call Synctoon inference
        self._create_placeholder(output_path, segment)
        return output_path
    
    def _create_placeholder(self, output_path: Path, segment: AnimationSegment) -> None:
        import subprocess
        cmd = [
            "ffmpeg", "-y", "-f", "lavfi", "-i",
            f"color=c=darkblue:size={self.style_config.resolution[0]}x{self.style_config.resolution[1]}:duration={segment.duration_sec}:rate={self.style_config.fps}",
            "-c:v", "libx264", "-pix_fmt", "yuv420p", "-t", str(segment.duration_sec), str(output_path)
        ]
        result = subprocess.run(cmd, capture_output=True, text=True)
        if result.returncode != 0:
            print(f"FFmpeg placeholder failed: {result.stderr}")
            fallback_cmd = [
                "ffmpeg", "-y", "-f", "lavfi", "-i",
                f"color=c=black:size={self.style_config.resolution[0]}x{self.style_config.resolution[1]}:duration={segment.duration_sec}",
                "-c:v", "libx264", "-pix_fmt", "yuv420p", "-t", str(segment.duration_sec), str(output_path)
            ]
            subprocess.run(fallback_cmd, capture_output=True, text=True)
        if not output_path.exists() or output_path.stat().st_size == 0:
            raise RuntimeError(f"Failed to create placeholder video at {output_path}")


class ComfyUIEngine(AnimationEngine):
    """ComfyUI backend for AI video generation."""
    
    def check_dependencies(self) -> bool:
        try:
            import requests
            return True
        except ImportError:
            return False
    
    def install_dependencies(self) -> bool:
        try:
            subprocess.run(["pip", "install", "requests", "websockets", "pillow"], check=True)
            return True
        except subprocess.CalledProcessError:
            return False
    
    def generate_segment(self, segment: AnimationSegment, character_data: Dict) -> Path:
        """Generate using ComfyUI API."""
        output_path = self.temp_dir / f"{segment.id}.mp4"
        
        # Build workflow
        workflow = self._build_workflow(segment, character_data)
        
        # Submit to ComfyUI
        # This would connect to a running ComfyUI instance
        self._create_placeholder(output_path, segment)
        return output_path
    
    def _build_workflow(self, segment: AnimationSegment, character_data: Dict) -> dict:
        """Build ComfyUI workflow JSON."""
        return {
            "prompt": segment.positive_prompt,
            "negative_prompt": segment.negative_prompt,
            "steps": self.style_config.steps,
            "cfg": self.style_config.cfg_scale,
            "seed": self.style_config.seed,
            "width": self.style_config.resolution[0],
            "height": self.style_config.resolution[1],
        }
    
    def _create_placeholder(self, output_path: Path, segment: AnimationSegment) -> None:
        import subprocess
        cmd = [
            "ffmpeg", "-y", "-f", "lavfi", "-i",
            f"color=c=darkblue:size={self.style_config.resolution[0]}x{self.style_config.resolution[1]}:duration={segment.duration_sec}:rate={self.style_config.fps}",
            "-c:v", "libx264", "-pix_fmt", "yuv420p", "-t", str(segment.duration_sec), str(output_path)
        ]
        result = subprocess.run(cmd, capture_output=True, text=True)
        if result.returncode != 0:
            print(f"FFmpeg placeholder failed: {result.stderr}")
            fallback_cmd = [
                "ffmpeg", "-y", "-f", "lavfi", "-i",
                f"color=c=black:size={self.style_config.resolution[0]}x{self.style_config.resolution[1]}:duration={segment.duration_sec}",
                "-c:v", "libx264", "-pix_fmt", "yuv420p", "-t", str(segment.duration_sec), str(output_path)
            ]
            subprocess.run(fallback_cmd, capture_output=True, text=True)
        if not output_path.exists() or output_path.stat().st_size == 0:
            raise RuntimeError(f"Failed to create placeholder video at {output_path}")


class AnimateDiffEngine(AnimationEngine):
    """AnimateDiff backend for AI video generation."""
    
    def check_dependencies(self) -> bool:
        try:
            import torch
            import diffusers
            return True
        except ImportError:
            return False
    
    def install_dependencies(self) -> bool:
        try:
            subprocess.run(["pip", "install", "torch", "diffusers", "transformers", "accelerate", "xformers"], check=True)
            return True
        except subprocess.CalledProcessError:
            return False
    
    def generate_segment(self, segment: AnimationSegment, character_data: Dict) -> Path:
        output_path = self.temp_dir / f"{segment.id}.mp4"
        self._create_placeholder(output_path, segment)
        return output_path
    
    def _create_placeholder(self, output_path: Path, segment: AnimationSegment) -> None:
        import subprocess
        cmd = [
            "ffmpeg", "-y", "-f", "lavfi", "-i",
            f"color=c=darkblue:size={self.style_config.resolution[0]}x{self.style_config.resolution[1]}:duration={segment.duration_sec}:rate={self.style_config.fps}",
            "-c:v", "libx264", "-pix_fmt", "yuv420p", "-t", str(segment.duration_sec), str(output_path)
        ]
        result = subprocess.run(cmd, capture_output=True, text=True)
        if result.returncode != 0:
            print(f"FFmpeg placeholder failed: {result.stderr}")
            fallback_cmd = [
                "ffmpeg", "-y", "-f", "lavfi", "-i",
                f"color=c=black:size={self.style_config.resolution[0]}x{self.style_config.resolution[1]}:duration={segment.duration_sec}",
                "-c:v", "libx264", "-pix_fmt", "yuv420p", "-t", str(segment.duration_sec), str(output_path)
            ]
            subprocess.run(fallback_cmd, capture_output=True, text=True)
        if not output_path.exists() or output_path.stat().st_size == 0:
            raise RuntimeError(f"Failed to create placeholder video at {output_path}")


class ManimEngine(AnimationEngine):
    """Manim backend for educational/math animations."""
    
    def check_dependencies(self) -> bool:
        try:
            import manim
            return True
        except ImportError:
            return False
    
    def install_dependencies(self) -> bool:
        try:
            subprocess.run(["pip", "install", "manim"], check=True)
            return True
        except subprocess.CalledProcessError:
            return False
    
    def generate_segment(self, segment: AnimationSegment, character_data: Dict) -> Path:
        output_path = self.temp_dir / f"{segment.id}.mp4"
        self._create_placeholder(output_path, segment)
        return output_path
    
    def _create_placeholder(self, output_path: Path, segment: AnimationSegment) -> None:
        import subprocess
        cmd = [
            "ffmpeg", "-y", "-f", "lavfi", "-i",
            f"color=c=darkblue:size={self.style_config.resolution[0]}x{self.style_config.resolution[1]}:duration={segment.duration_sec}:rate={self.style_config.fps}",
            "-c:v", "libx264", "-pix_fmt", "yuv420p", "-t", str(segment.duration_sec), str(output_path)
        ]
        result = subprocess.run(cmd, capture_output=True, text=True)
        if result.returncode != 0:
            print(f"FFmpeg placeholder failed: {result.stderr}")
            fallback_cmd = [
                "ffmpeg", "-y", "-f", "lavfi", "-i",
                f"color=c=black:size={self.style_config.resolution[0]}x{self.style_config.resolution[1]}:duration={segment.duration_sec}",
                "-c:v", "libx264", "-pix_fmt", "yuv420p", "-t", str(segment.duration_sec), str(output_path)
            ]
            subprocess.run(fallback_cmd, capture_output=True, text=True)
        if not output_path.exists() or output_path.stat().st_size == 0:
            raise RuntimeError(f"Failed to create placeholder video at {output_path}")


class Live2DEngine(AnimationEngine):
    """Live2D Cubism backend for VTuber-style animation."""
    
    def check_dependencies(self) -> bool:
        # Would need Live2D Cubism SDK
        return False
    
    def install_dependencies(self) -> bool:
        return False
    
    def generate_segment(self, segment: AnimationSegment, character_data: Dict) -> Path:
        output_path = self.temp_dir / f"{segment.id}.mp4"
        self._create_placeholder(output_path, segment)
        return output_path
    
    def _create_placeholder(self, output_path: Path, segment: AnimationSegment) -> None:
        import subprocess
        cmd = [
            "ffmpeg", "-y", "-f", "lavfi", "-i",
            f"color=c=darkblue:size={self.style_config.resolution[0]}x{self.style_config.resolution[1]}:duration={segment.duration_sec}:rate={self.style_config.fps}",
            "-c:v", "libx264", "-pix_fmt", "yuv420p", "-t", str(segment.duration_sec), str(output_path)
        ]
        result = subprocess.run(cmd, capture_output=True, text=True)
        if result.returncode != 0:
            print(f"FFmpeg placeholder failed: {result.stderr}")
            fallback_cmd = [
                "ffmpeg", "-y", "-f", "lavfi", "-i",
                f"color=c=black:size={self.style_config.resolution[0]}x{self.style_config.resolution[1]}:duration={segment.duration_sec}",
                "-c:v", "libx264", "-pix_fmt", "yuv420p", "-t", str(segment.duration_sec), str(output_path)
            ]
            subprocess.run(fallback_cmd, capture_output=True, text=True)
        if not output_path.exists() or output_path.stat().st_size == 0:
            raise RuntimeError(f"Failed to create placeholder video at {output_path}")


# Engine registry
ENGINE_REGISTRY: Dict[AnimationBackend, type] = {
    AnimationBackend.STICKMAN_VIDEO_DIRECTOR: StickmanVideoDirectorEngine,
    AnimationBackend.SYNCTOON: SynctoonEngine,
    AnimationBackend.COMFYUI: ComfyUIEngine,
    AnimationBackend.ANIMATEDIFF: AnimateDiffEngine,
    AnimationBackend.MANIM: ManimEngine,
    AnimationBackend.LIVE2D: Live2DEngine,
}


def get_engine(backend: AnimationBackend, style_config: StyleConfig) -> AnimationEngine:
    """Get engine instance for backend."""
    engine_class = ENGINE_REGISTRY.get(backend)
    if not engine_class:
        raise ValueError(f"No engine for backend: {backend}")
    return engine_class(style_config)


def get_style_config(style: AnimationStyle) -> StyleConfig:
    """Get default style configuration."""
    return DEFAULT_STYLE_CONFIGS.get(style, StyleConfig(style=style, backend=AnimationBackend.CUSTOM))


__all__ = [
    "AnimationStyle",
    "AnimationBackend",
    "StyleConfig",
    "AnimationSegment",
    "AnimationJob",
    "AnimationEngine",
    "StickmanVideoDirectorEngine",
    "SynctoonEngine",
    "ComfyUIEngine",
    "AnimateDiffEngine",
    "ManimEngine",
    "Live2DEngine",
    "DEFAULT_STYLE_CONFIGS",
    "ENGINE_REGISTRY",
    "get_engine",
    "get_style_config",
]