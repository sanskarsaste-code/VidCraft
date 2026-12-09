"""
VidCraft - AI Storytelling Video Generator
Free, open-source tool for creating viral gaming/creator story videos
"""

from pathlib import Path

__version__ = "0.1.0"
__author__ = "VidCraft Team"
__description__ = "Free AI storytelling video generator for gaming and creator content"

from .config import (
    CHARACTERS, ANIMATION_STYLES, TTS_ENGINES, CAPTION_STYLES,
    SCRIPT_TEMPLATES, LONG_FORM, SHORTS, TIKTOK,
    VideoSpec, Character
)
from .script_templates import get_template, list_templates, TEMPLATES
from .characters import Character as CharacterClass, init_default_characters, get_character
from .animation import AnimationStyle, get_style_config, get_engine
from .audio import TTSEngine, TTSConfig, get_tts_engine
from .compose import VideoFormat, ComposeJob, VideoComposer, create_job

__all__ = [
    "CHARACTERS",
    "ANIMATION_STYLES",
    "TTS_ENGINES",
    "CAPTION_STYLES",
    "SCRIPT_TEMPLATES",
    "LONG_FORM",
    "SHORTS",
    "TIKTOK",
    "VideoSpec",
    "Character",
    "get_template",
    "list_templates",
    "TEMPLATES",
    "CharacterClass",
    "init_default_characters",
    "get_character",
    "AnimationStyle",
    "get_style_config",
    "get_engine",
    "TTSEngine",
    "TTSConfig",
    "get_tts_engine",
    "VideoFormat",
    "ComposeJob",
    "VideoComposer",
    "create_job",
]

# Convenience function
def create_video(
    topic: str,
    template_id: str,
    animation_style: AnimationStyle,
    channel_id: str = "default",
    output_formats: list = None,
    tts_engine: TTSEngine = TTSEngine.PIPER,
    voice_id: str = "male_narrator_deep",
    progress_callback: callable = None,
    work_dir: Path = Path("output"),
    custom_title: str = None,
    custom_description: str = None,
    custom_tags: list = None,
) -> list:
    """One-liner to create a complete video."""
    job = create_job(
        channel_id=channel_id,
        topic=topic,
        template_id=template_id,
        animation_style=animation_style,
        output_formats=output_formats,
        tts_engine=tts_engine,
        voice_id=voice_id,
        work_dir=work_dir,
        custom_title=custom_title,
        custom_description=custom_description,
        custom_tags=custom_tags,
    )
    
    composer = VideoComposer(job)
    return composer.run(progress_callback=progress_callback)


# CLI entry point
def main():
    import argparse
    parser = argparse.ArgumentParser(description="VidCraft - AI Storytelling Video Generator")
    parser.add_argument("topic", help="Video topic (e.g., 'Minecraft', 'Elden Ring', 'coding')")
    parser.add_argument("template", help=f"Template ID: {', '.join(TEMPLATES.keys())}")
    parser.add_argument("--style", default="stickman_minimal", help="Animation style")
    parser.add_argument("--formats", nargs="+", default=["youtube_long"], help="Output formats")
    parser.add_argument("--channel", default="default", help="Channel ID")
    parser.add_argument("--tts", default="edge_tts", help="TTS engine")
    parser.add_argument("--voice", default="male_narrator_deep", help="Voice ID")
    parser.add_argument("--work-dir", default="output", help="Working directory")
    
    args = parser.parse_args()
    
    # Convert string args to enums
    style = AnimationStyle(args.style)
    formats = [VideoFormat(f) for f in args.formats]
    tts = TTSEngine(args.tts)
    
    print(f"Creating video: {args.topic} | {args.template} | {style.value}")
    
    def progress(p, msg):
        print(f"  [{p*100:.0f}%] {msg}")
    
    outputs = create_video(
        topic=args.topic,
        template_id=args.template,
        animation_style=style,
        channel_id=args.channel,
        output_formats=formats,
        tts_engine=tts,
        voice_id=args.voice,
        progress_callback=progress,
    )
    
    print(f"\n✅ Done! Outputs:")
    for out in outputs:
        print(f"  {out}")


if __name__ == "__main__":
    main()