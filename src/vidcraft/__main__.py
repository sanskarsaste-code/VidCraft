"""
VidCraft CLI Entry Point
"""

import click
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from pathlib import Path
import sys

from .config import (
    CHARACTERS, ANIMATION_STYLES, TTS_ENGINES, CAPTION_STYLES,
    SCRIPT_TEMPLATES, LONG_FORM, SHORTS, TIKTOK
)
from .script_templates import get_template, list_templates
from .compose import (
    VideoFormat, create_job, VideoComposer,
    AnimationStyle
)
from .audio import TTSEngine

console = Console()


@click.group()
@click.version_option(version="0.1.0", prog_name="vidcraft")
def cli():
    """VidCraft - Free AI Storytelling Video Generator
    
    Create viral gaming/creator story videos with consistent characters,
    professional sound design, and multiple animation styles.
    """
    pass


@cli.command()
@click.argument("topic", type=str)
@click.argument("template", type=click.Choice(list(SCRIPT_TEMPLATES.keys())))
@click.option("--style", "-s", default="stickman_minimal", 
              type=click.Choice(list(ANIMATION_STYLES.keys())),
              help="Animation style")
@click.option("--format", "-f", "formats", multiple=True,
              default=["youtube_long"],
              type=click.Choice([f.value for f in VideoFormat]),
              help="Output format(s) (can specify multiple)")
@click.option("--channel", "-c", default="default", help="Channel ID")
@click.option("--tts", "-t", default="piper_male",
              type=click.Choice(list(TTS_ENGINES.keys())),
              help="TTS engine")
@click.option("--work-dir", "-w", default="output", help="Working directory")
@click.option("--dry-run", is_flag=True, help="Show plan without executing")
def create(topic, template, style, formats, channel, tts, work_dir, dry_run):
    """Create a complete video from script to final render."""
    
    # Validate
    try:
        animation_style = AnimationStyle(style)
    except ValueError:
        console.print(f"[red]Invalid style: {style}[/red]")
        return
    
    output_formats = [VideoFormat(f) for f in formats]
    
    # Map config TTS keys to TTSEngine enum
    tts_map = {
        "piper_male": TTSEngine.PIPER,
        "piper_male_fast": TTSEngine.PIPER,
        "bark_expressive": TTSEngine.BARK,
        "kokoro_clean": TTSEngine.KOKORO if hasattr(TTSEngine, "KOKORO") else TTSEngine.PIPER,
    }
    tts_engine = tts_map.get(tts, TTSEngine.PIPER)
    
    console.print(Panel.fit(
        f"[bold]Creating Video[/bold]\n"
        f"Topic: {topic}\n"
        f"Template: {template}\n"
        f"Style: {style} ({ANIMATION_STYLES[style].name})\n"
        f"Formats: {', '.join(formats)}\n"
        f"TTS: {tts} ({TTS_ENGINES[tts].voice})",
        title="VidCraft"
    ))
    
    if dry_run:
        # Show script preview
        tmpl = get_template(template, topic=topic)
        segments = tmpl.generate_segments()
        
        table = Table(title="Script Plan")
        table.add_column("#", style="cyan")
        table.add_column("Title", style="white")
        table.add_column("Duration", style="yellow")
        table.add_column("Emotion", style="magenta")
        table.add_column("Characters", style="green")
        
        total = 0
        for i, seg in enumerate(segments):
            table.add_row(
                str(i+1),
                seg.title,
                f"{seg.duration_sec}s",
                seg.emotion,
                ", ".join(seg.characters)
            )
            total += seg.duration_sec
        
        table.add_row("", "[bold]TOTAL[/bold]", f"[bold]{total}s[/bold]", "", "")
        console.print(table)
        return
    
    # Create job and run
    job = create_job(
        channel_id=channel,
        topic=topic,
        template_id=template,
        animation_style=animation_style,
        output_formats=output_formats,
        tts_engine=tts_engine,
        work_dir=Path(work_dir),
    )
    
    def progress(p, msg):
        console.print(f"  [cyan]{p*100:.0f}%[/cyan] {msg}")
    
    try:
        composer = VideoComposer(job)
        outputs = composer.run(progress_callback=progress)
        
        console.print(Panel.fit(
            f"[green]✅ Done![/green]\n\n" + "\n".join(f"  {o}" for o in outputs),
            title="Outputs"
        ))
    except Exception as e:
        console.print(f"[red]❌ Error: {e}[/red]")
        sys.exit(1)


@cli.command()
def list_templates_cmd():
    """List available script templates."""
    table = Table(title="Script Templates")
    table.add_column("ID", style="cyan")
    table.add_column("Name", style="white")
    table.add_column("Description", style="dim")
    table.add_column("Long/Short", style="yellow")
    table.add_column("Recommended Styles", style="green")
    
    for tid in SCRIPT_TEMPLATES:
        tmpl = get_template(tid, topic="gaming")
        styles = ", ".join(tmpl.RECOMMENDED_STYLES[:3])
        duration_type = "Long" if tmpl.DEFAULT_DURATION_SEC > 180 else "Short"
        table.add_row(tid, tmpl.NAME, tmpl.DESCRIPTION[:60]+"...", duration_type, styles)
    
    console.print(table)


@cli.command()
def list_styles():
    """List available animation styles."""
    table = Table(title="Animation Styles")
    table.add_column("ID", style="cyan")
    table.add_column("Name", style="white")
    table.add_column("Pipeline", style="yellow")
    table.add_column("Best For", style="green")
    table.add_column("Consistency", style="magenta")
    table.add_column("GPU", style="red")
    table.add_column("Min/Min", style="cyan")
    
    for sid, style in ANIMATION_STYLES.items():
        table.add_row(
            sid, style.name, style.pipeline,
            ", ".join(style.best_for[:3]),
            style.character_consistency,
            "Yes" if style.gpu_required else "No",
            f"{style.estimated_min_per_minute:.1f}"
        )
    
    console.print(table)


@cli.command()
def list_tts():
    """List available TTS engines."""
    table = Table(title="TTS Engines")
    table.add_column("ID", style="cyan")
    table.add_column("Engine", style="white")
    table.add_column("Voice", style="yellow")
    table.add_column("Sample Rate", style="green")
    table.add_column("GPU", style="red")
    
    for tid, cfg in TTS_ENGINES.items():
        table.add_row(tid, cfg.engine, cfg.voice, str(cfg.sample_rate),
                      "Yes" if cfg.gpu_required else "No")
    
    console.print(table)


@cli.command()
def list_characters():
    """List available characters."""
    table = Table(title="Characters")
    table.add_column("ID", style="cyan")
    table.add_column("Name", style="white")
    table.add_column("Role", style="yellow")
    table.add_column("Archetype", style="green")
    table.add_column("Voice", style="magenta")
    table.add_column("Traits", style="dim")
    
    for cid, char in CHARACTERS.items():
        table.add_row(
            cid, char.name, char.role, char.archetype,
            char.voice_profile,
            ", ".join(char.visual_traits[:3])
        )
    
    console.print(table)


@cli.command()
@click.argument("template", type=click.Choice(list(SCRIPT_TEMPLATES.keys())))
@click.argument("topic", type=str)
def preview(template, topic):
    """Preview script for a template/topic combination."""
    tmpl = get_template(template, topic=topic)
    segments = tmpl.generate_segments()
    
    console.print(Panel.fit(
        f"[bold]{tmpl.NAME}[/bold]\n"
        f"Topic: {topic}\n"
        f"Total: {sum(s.duration_sec for s in segments)}s",
        title="Script Preview"
    ))
    
    for i, seg in enumerate(segments):
        console.print(f"\n[cyan]{i+1}. {seg.title}[/cyan] ({seg.duration_sec}s)")
        console.print(f"   [dim]Emotion:[/dim] {seg.emotion}")
        console.print(f"   [dim]Location:[/dim] {seg.location}")
        console.print(f"   [dim]Characters:[/dim] {', '.join(seg.characters)}")
        console.print(f"   [dim]Audio cues:[/dim] {', '.join(seg.audio_cues) or 'none'}")
        console.print(f"   {seg.content[:200]}...")


@cli.command()
@click.option("--channel", "-c", default="default", help="Channel ID")
def init(channel):
    """Initialize a new VidCraft project."""
    import json
    from pathlib import Path
    
    config_dir = Path.cwd() / "vidcraft_config"
    config_dir.mkdir(exist_ok=True)
    
    config = {
        "channel_id": channel,
        "base_dir": str(config_dir / "output"),
        "assets_dir": str(config_dir / "assets"),
        "default_style": "stickman_minimal",
        "default_tts": "piper_male",
        "default_format": "youtube_long",
        "characters": {
            "alex": {"name": "Alex", "role": "protagonist", "voice_profile": "en_US-lessac-medium"},
            "sam": {"name": "Sam", "role": "co_protagonist", "voice_profile": "en_US-lessac-medium"},
            "jordan": {"name": "Jordan", "role": "mentor", "voice_profile": "en_US-lessac-medium"},
            "casey": {"name": "Casey", "role": "rival", "voice_profile": "en_US-lessac-medium"},
        }
    }
    
    config_path = config_dir / "config.json"
    with open(config_path, "w") as f:
        json.dump(config, indent=2, fp=f)
    
    console.print(f"[green]✅ Created config at {config_path}[/green]")
    console.print(f"[green]✅ Working directory: {config['base_dir']}[/green]")
    console.print("\nNext steps:")
    console.print("  1. Edit vidcraft_config/config.json for your channel")
    console.print("  2. Run: vidcraft create 'your topic' road_to_subs")
    console.print("  3. Or open the Colab notebook for GPU rendering")


if __name__ == "__main__":
    cli()