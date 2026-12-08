"""
VidCraft Configuration
Central configuration for paths, styles, defaults, and pipeline settings.
"""

from pathlib import Path
from dataclasses import dataclass, field
from typing import Dict, List, Optional
import os

# ─── Base Paths ───
ROOT = Path(__file__).resolve().parents[3]
SRC = ROOT / "src"
ASSETS = ROOT / "assets"
COLAB = ROOT / "colab"
EXAMPLES = ROOT / "examples"
SCRIPTS = ROOT / "scripts"
OUTPUT = ROOT / "output"
TEMP = ROOT / "temp"

# Ensure directories exist
for p in [OUTPUT, TEMP, ASSETS / "characters", ASSETS / "styles", ASSETS / "backgrounds", ASSETS / "sfx", ASSETS / "music"]:
    p.mkdir(parents=True, exist_ok=True)

# ─── Video Specs ───
@dataclass
class VideoSpec:
    width: int
    height: int
    fps: int
    aspect: str
    duration_range: tuple  # (min_sec, max_sec)
    bitrate: str
    codec: str = "libx264"
    preset: str = "medium"
    crf: int = 20

LONG_FORM = VideoSpec(
    width=1920, height=1080, fps=30, aspect="16:9",
    duration_range=(300, 900),  # 5-15 min
    bitrate="10M"
)

SHORTS = VideoSpec(
    width=1080, height=1920, fps=30, aspect="9:16",
    duration_range=(30, 180),  # 30s-3min
    bitrate="6M"
)

TIKTOK = VideoSpec(
    width=1080, height=1920, fps=30, aspect="9:16",
    duration_range=(15, 60),
    bitrate="5M"
)

# ─── Character Definitions ───
@dataclass
class Character:
    id: str
    name: str
    role: str
    archetype: str
    visual_traits: List[str]
    personality: List[str]
    voice_profile: str  # TTS voice identifier
    color_hex: str
    
    # Asset paths (populated after generation)
    synctoon_dir: Optional[Path] = None
    lora_path: Optional[Path] = None
    flux_reference: Optional[Path] = None
    stickman_style: str = "minimal"

CHARACTERS = {
    "alex": Character(
        id="alex",
        name="Alex",
        role="protagonist",
        archetype="The Grinder",
        visual_traits=["hoodie", "headset", "tired_eyes", "determined_jaw", "messy_desk"],
        personality=["persistent", "self_critical", "data_driven", "late_night_worker"],
        voice_profile="en_US-lessac-medium",  # Piper male
        color_hex="#2E86DE"
    ),
    "sam": Character(
        id="sam",
        name="Sam",
        role="co_protagonist",
        archetype="The Strategist",
        visual_traits=["glasses", "clean_setup", "notebook", "calm_posture", "dual_monitors"],
        personality=["analytical", "planner", "optimistic", "systems_thinker"],
        voice_profile="en_US-lessac-medium",  # Same base, different pitch
        color_hex="#10AC84"
    ),
    "jordan": Character(
        id="jordan",
        name="Jordan",
        role="mentor",
        archetype="The Vet",
        visual_traits=["beard", "vintage_mic", "worn_chair", "warm_lighting", "plaque_wall"],
        personality=["experienced", "encouraging", "realistic", "storyteller"],
        voice_profile="en_US-lessac-medium",
        color_hex="#EE5253"
    ),
    "casey": Character(
        id="casey",
        name="Casey",
        role="rival",
        archetype="The Natural",
        visual_traits=["effortless_style", "gaming_chair_rgb", "viral_award", "confident_smile", "clean_aesthetic"],
        personality=["lucky", "charismatic", "unintentionally_demotivating", "genuinely_nice"],
        voice_profile="en_US-lessac-medium",
        color_hex="#F79F1F"
    ),
}

# ─── Animation Styles ───
@dataclass
class AnimationStyle:
    id: str
    name: str
    pipeline: str  # stickman, synctoon, animatediff, flux_klein, manim
    description: str
    best_for: List[str]
    character_consistency: str  # high, medium, low
    gpu_required: bool
    estimated_min_per_minute: float
    style_params: Dict = field(default_factory=dict)

ANIMATION_STYLES = {
    "stickman_minimal": AnimationStyle(
        id="stickman_minimal",
        name="Minimal Line Art",
        pipeline="stickman",
        description="Clean single-weight lines, high contrast, fast production",
        best_for=["comedy", "relatable", "educational", "fast_paced"],
        character_consistency="high",
        gpu_required=False,
        estimated_min_per_minute=0.5,
        style_params={"line_weight": 2, "color": "monochrome", "background": "solid"}
    ),
    "stickman_caveman": AnimationStyle(
        id="stickman_caveman",
        name="Prehistoric Caveman",
        pipeline="stickman",
        description="Rough charcoal textures, primal energy, humorous",
        best_for=["gaming_fails", "primal_reactions", "comedy"],
        character_consistency="high",
        gpu_required=False,
        estimated_min_per_minute=0.5,
        style_params={"texture": "charcoal", "palette": "earth_tones"}
    ),
    "stickman_meme": AnimationStyle(
        id="stickman_meme",
        name="Dynamic Meme Style",
        pipeline="stickman",
        description="Exaggerated expressions, impact frames, internet culture",
        best_for=["reactions", "commentary", "viral_shorts"],
        character_consistency="high",
        gpu_required=False,
        estimated_min_per_minute=0.5,
        style_params={"expressions": "exaggerated", "impact_frames": True}
    ),
    "stickman_rubber_hose": AnimationStyle(
        id="stickman_rubber_hose",
        name="1930s Rubber Hose",
        pipeline="stickman",
        description="Bouncy limbs, pie eyes, vintage cartoon physics",
        best_for=["nostalgia", "wholesome", "storytelling"],
        character_consistency="high",
        gpu_required=False,
        estimated_min_per_minute=0.5,
        style_params={"limb_physics": "rubber", "eye_style": "pie"}
    ),
    "stickman_pixel": AnimationStyle(
        id="stickman_pixel",
        name="Retro Pixel Theater",
        pipeline="stickman",
        description="Pixel art aesthetic, CRT scanlines, game UI elements",
        best_for=["gaming", "retro", "dev_logs"],
        character_consistency="high",
        gpu_required=False,
        estimated_min_per_minute=0.5,
        style_params={"pixel_size": 4, "scanlines": True, "palette": "gameboy"}
    ),
    "stickman_ghibli": AnimationStyle(
        id="stickman_ghibli",
        name="Ghibli-Inspired",
        pipeline="stickman",
        description="Soft watercolor, detailed nature, emotional lighting",
        best_for=["emotional_journey", "burnout", "reflection"],
        character_consistency="high",
        gpu_required=False,
        estimated_min_per_minute=0.5,
        style_params={"render": "watercolor", "lighting": "soft", "nature_detail": "high"}
    ),
    "synctoon_default": AnimationStyle(
        id="synctoon_default",
        name="2D Cut-out + Lip-sync",
        pipeline="synctoon",
        description="Layered PNG characters, phoneme-perfect lip-sync, expressive",
        best_for=["talking_head", "educational", "character_driven"],
        character_consistency="high",
        gpu_required=False,
        estimated_min_per_minute=2.0,
        style_params={"fps": 24, "blink_interval": 80}
    ),
    "anime_cinematic": AnimationStyle(
        id="anime_cinematic",
        name="Anime Cinematic (AnimateDiff + LoRA)",
        pipeline="animatediff",
        description="Fluid motion, cinematic lighting, consistent character via LoRA",
        best_for=["cinematic_story", "emotional_arc", "high_production"],
        character_consistency="high",
        gpu_required=True,
        estimated_min_per_minute=15.0,
        style_params={"model": "SDXL", "motion_module": "v15", "steps": 25}
    ),
    "flux_consistent": AnimationStyle(
        id="flux_consistent",
        name="FLUX.2 Klein Consistent Panels",
        pipeline="flux_klein",
        description="Single reference image, 11s/panel on T4, Apache-2.0",
        best_for=["storyboards", "comic_style", "fast_iteration"],
        character_consistency="high",
        gpu_required=True,
        estimated_min_per_minute=3.0,
        style_params={"model": "FLUX.2-klein-4B", "steps": 4, "resolution": 768}
    ),
    "manim_edu": AnimationStyle(
        id="manim_edu",
        name="Manim Educational",
        pipeline="manim",
        description="Code-driven math/analytics visualizations, precise",
        best_for=["analytics_breakdown", "growth_charts", "strategy_explained"],
        character_consistency="low",
        gpu_required=False,
        estimated_min_per_minute=5.0,
        style_params={"quality": "high", "format": "mp4"}
    ),
}

# ─── TTS Configuration ───
@dataclass
class TTSConfig:
    engine: str  # piper, bark, kokoro
    voice: str
    speed: float
    pitch: float
    sample_rate: int
    gpu_required: bool

TTS_ENGINES = {
    "piper_male": TTSConfig(
        engine="piper",
        voice="en_US-lessac-medium",  # Deep male narrator
        speed=1.0,
        pitch=0.0,
        sample_rate=22050,
        gpu_required=False
    ),
    "piper_male_fast": TTSConfig(
        engine="piper",
        voice="en_US-lessac-medium",
        speed=1.15,
        pitch=0.0,
        sample_rate=22050,
        gpu_required=False
    ),
    "bark_expressive": TTSConfig(
        engine="bark",
        voice="v2/en_speaker_6",  # Male, expressive
        speed=1.0,
        pitch=0.0,
        sample_rate=24000,
        gpu_required=True
    ),
    "kokoro_clean": TTSConfig(
        engine="kokoro",
        voice="am_michael",  # Male US
        speed=1.0,
        pitch=0.0,
        sample_rate=24000,
        gpu_required=False
    ),
}

DEFAULT_TTS = "piper_male"

# ─── SFX Configuration ───
SFX_CATEGORIES = {
    "ui": ["click", "whoosh", "pop", "notification", "error", "success"],
    "gaming": ["level_up", "coin", "explosion", "jump", "damage", "victory", "defeat"],
    "ambient": ["room_tone", "keyboard_typing", "mouse_click", "fan_hum", "rain", "cafe"],
    "emotional": ["heartbeat", "sigh", "gasp", "dramatic_hit", "tension_rise", "relief"],
    "transition": ["swipe", "zoom", "glitch", "flash", "rewind", "fast_forward"],
    "music_stingers": ["intro", "outro", "chapter", "cliffhanger", "reveal", "montage"],
}

# ─── Caption Styles (Viral) ───
@dataclass
class CaptionStyle:
    id: str
    name: str
    font: str
    font_size: int
    color: str
    highlight_color: str
    outline_color: str
    outline_width: int
    position: str  # bottom, center, dynamic
    animation: str  # karaoke, word_pop, typewriter, none
    shadow: bool

CAPTION_STYLES = {
    "viral_yellow": CaptionStyle(
        id="viral_yellow",
        name="Viral Yellow (MrBeast style)",
        font="Anton",
        font_size=72,
        color="#FFFF00",
        highlight_color="#FF6B00",
        outline_color="#000000",
        outline_width=4,
        position="bottom",
        animation="karaoke",
        shadow=True
    ),
    "clean_white": CaptionStyle(
        id="clean_white",
        name="Clean White (Educational)",
        font="Inter",
        font_size=56,
        color="#FFFFFF",
        highlight_color="#00D4FF",
        outline_color="#000000",
        outline_width=3,
        position="bottom",
        animation="word_pop",
        shadow=True
    ),
    "bold_red": CaptionStyle(
        id="bold_red",
        name="Bold Red (High retention)",
        font="Bebas Neue",
        font_size=68,
        color="#FF3333",
        highlight_color="#FFFFFF",
        outline_color="#000000",
        outline_width=4,
        position="center",
        animation="karaoke",
        shadow=True
    ),
    "minimal_gray": CaptionStyle(
        id="minimal_gray",
        name="Minimal Gray (Aesthetic)",
        font="Space Grotesk",
        font_size=48,
        color="#CCCCCC",
        highlight_color="#FFFFFF",
        outline_color="#111111",
        outline_width=2,
        position="bottom",
        animation="typewriter",
        shadow=False
    ),
}

DEFAULT_CAPTION_STYLE = "viral_yellow"

# ─── Script Templates ───
SCRIPT_TEMPLATES = {
    "road_to_subs": "road_to_subs",
    "quit_job": "quit_job",
    "how_i_grew": "how_i_grew",
    "burnout": "burnout",
    "gamer_to_creator": "gamer_to_creator",
    "viral_video": "viral_video",
    "day_in_life": "day_in_life",
    "earnings_reveal": "earnings_reveal",
}

# ─── Colab Configuration ───
COLAB_CONFIG = {
    "runtime": "T4 GPU",
    "drive_mount": "/content/drive",
    "project_dir": "/content/vidcraft",
    "output_dir": "/content/drive/MyDrive/vidcraft_output",
    "cache_dir": "/content/cache",
    "python_version": "3.10",
    "cuda_version": "12.1",
    "timeout_minutes": 120,
}

# ─── GitHub Actions ───
GITHUB_ACTIONS = {
    "test_on": ["ubuntu-latest"],
    "python_versions": ["3.10", "3.11"],
    "cache_key": "vidcraft-{hash}",
    "artifact_retention_days": 7,
}

# ─── Export All ───
__all__ = [
    "ROOT", "SRC", "ASSETS", "COLAB", "EXAMPLES", "SCRIPTS", "OUTPUT", "TEMP",
    "VideoSpec", "LONG_FORM", "SHORTS", "TIKTOK",
    "Character", "CHARACTERS",
    "AnimationStyle", "ANIMATION_STYLES",
    "TTSConfig", "TTS_ENGINES", "DEFAULT_TTS",
    "SFX_CATEGORIES",
    "CaptionStyle", "CAPTION_STYLES", "DEFAULT_CAPTION_STYLE",
    "SCRIPT_TEMPLATES",
    "COLAB_CONFIG", "GITHUB_ACTIONS",
]