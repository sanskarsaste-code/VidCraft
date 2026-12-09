"""VidCraft CLI for GitHub Actions - reads config from env vars, generates video, saves to ./output"""
import os
import sys
import json
import traceback
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent.parent / "src"))


def main():
    print("=" * 60)
    print("VidCraft GitHub Actions Generator")
    print("=" * 60)

    topic = os.environ.get("VIDCRAFT_TOPIC", "")
    template = os.environ.get("VIDCRAFT_TEMPLATE", "road_to_subs")
    style = os.environ.get("VIDCRAFT_STYLE", "stickman_minimal")
    formats_raw = os.environ.get("VIDCRAFT_FORMATS", '["youtube_long"]')
    tts_engine = os.environ.get("VIDCRAFT_TTS", "piper_male")
    channel_id = os.environ.get("VIDCRAFT_CHANNEL", "default_channel")
    custom_title = os.environ.get("VIDCRAFT_TITLE", "")
    custom_desc = os.environ.get("VIDCRAFT_DESC", "")
    custom_tags = os.environ.get("VIDCRAFT_TAGS", "")

    print(f"Topic:     {topic}")
    print(f"Template:  {template}")
    print(f"Style:     {style}")
    print(f"Formats:   {formats_raw}")
    print(f"TTS:       {tts_engine}")
    print(f"Channel:   {channel_id}")

    if not topic:
        print("ERROR: VIDCRAFT_TOPIC is required", file=sys.stderr)
        sys.exit(1)

    try:
        formats = json.loads(formats_raw)
    except json.JSONDecodeError:
        formats = ["youtube_long"]
    if not formats:
        formats = ["youtube_long"]

    tags = [t.strip() for t in custom_tags.split(",") if t.strip()] if custom_tags else []

    try:
        from vidcraft import create_video, AnimationStyle, VideoFormat, TTSEngine
    except ImportError as e:
        print(f"ERROR: Cannot import vidcraft: {e}", file=sys.stderr)
        traceback.print_exc()
        sys.exit(1)

    # Map style string to enum (CPU-only styles guaranteed available)
    try:
        anim_style = AnimationStyle(style)
    except ValueError:
        print(f"WARNING: Unknown style '{style}', falling back to stickman_minimal")
        anim_style = AnimationStyle("stickman_minimal")

    # Map format strings to enums
    output_formats = []
    for f in formats:
        try:
            output_formats.append(VideoFormat(f))
        except ValueError:
            print(f"WARNING: Unknown format '{f}', skipping")

    if not output_formats:
        output_formats = [VideoFormat("youtube_long")]

    # Map TTS engine string to enum (CPU-safe fallback)
    tts_map = {
        "piper_male": TTSEngine.PIPER,
        "piper_male_fast": TTSEngine.PIPER,
        "bark_expressive": getattr(TTSEngine, "BARK", TTSEngine.PIPER),
        "kokoro_clean": getattr(TTSEngine, "KOKORO", TTSEngine.PIPER),
    }
    tts_enum = tts_map.get(tts_engine, TTSEngine.PIPER)

    def progress_cb(p, msg):
        print(f"[{int(p * 100):3d}%] {msg}", flush=True)

    print("-" * 60)
    print("Starting generation...")
    print("-" * 60)

    output_dir = Path("output").resolve()
    output_dir.mkdir(parents=True, exist_ok=True)

    outputs = create_video(
        topic=topic,
        template_id=template,
        animation_style=anim_style,
        channel_id=channel_id,
        output_formats=output_formats,
        tts_engine=tts_enum,
        voice_id="male_narrator_deep",
        work_dir=output_dir,
        custom_title=custom_title or None,
        custom_description=custom_desc or None,
        custom_tags=tags or None,
        progress_callback=progress_cb,
    )

    print("-" * 60)
    print("GENERATION COMPLETE")
    print("-" * 60)
    for out in outputs:
        p = Path(out)
        size_mb = p.stat().st_size / (1024 * 1024) if p.exists() else 0
        print(f"  {p.name} ({size_mb:.1f} MB) -> {p}")

    # Write a manifest for the artifact
    manifest = {
        "topic": topic,
        "template": template,
        "style": style,
        "formats": [f.value for f in output_formats],
        "tts_engine": tts_engine,
        "channel_id": channel_id,
        "files": [str(Path(o).name) for o in outputs],
    }
    (output_dir / "manifest.json").write_text(json.dumps(manifest, indent=2))
    print(f"Manifest written to {output_dir / 'manifest.json'}")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"FATAL: {e}", file=sys.stderr)
        traceback.print_exc()
        sys.exit(1)
