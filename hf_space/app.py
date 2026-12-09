"""VidCraft - Hugging Face Space (Gradio) - Cloud hosted, free GPU, works 24/7"""
import gradio as gr
from vidcraft import create_video, AnimationStyle, VideoFormat, TTSEngine
from vidcraft.config import ANIMATION_STYLES, TTS_ENGINES, VIDEO_TEMPLATES
from pathlib import Path
import shutil
import traceback
import os

# Options from VidCraft config
TEMPLATES = [(t.replace('_', ' ').title(), t) for t in VIDEO_TEMPLATES.keys()]
STYLES = [(s.name, s.value) for s in AnimationStyle]
FORMATS = [(f.value.replace('_', ' ').title(), f.value) for f in VideoFormat]
TTS_LIST = [(k.replace('_', ' ').title(), k) for k in TTS_ENGINES.keys()]

# Output directory (persistent on HF Spaces)
OUTPUT_DIR = Path("/data/vidcraft_output")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

def generate(topic, template, style, formats, tts_engine, channel_id, custom_title, custom_desc, custom_tags, progress=gr.Progress()):
    if not topic.strip():
        return "[ERROR] Topic required", None, gr.update(visible=False)
    if not formats:
        return "[ERROR] Select at least one format", None, gr.update(visible=False)
    try:
        progress(0.05, desc="Starting...")
        anim_style = AnimationStyle(style)
        output_formats = [VideoFormat(f) for f in formats]
        
        tts_map = {
            "piper_male": TTSEngine.PIPER,
            "piper_male_fast": TTSEngine.PIPER,
            "bark_expressive": TTSEngine.BARK,
            "kokoro_clean": getattr(TTSEngine, "KOKORO", TTSEngine.PIPER),
        }
        tts_enum = tts_map.get(tts_engine, TTSEngine.PIPER)
        
        def cb(p, msg):
            progress(0.1 + p * 0.8, desc=msg)
        
        outputs = create_video(
            topic=topic, template_id=template, animation_style=anim_style,
            channel_id=channel_id, output_formats=output_formats,
            tts_engine=tts_enum, progress_callback=cb
        )
        
        progress(0.9, desc="Saving...")
        drive_out = OUTPUT_DIR / channel_id / template
        drive_out.mkdir(parents=True, exist_ok=True)
        copied = []
        for out in outputs:
            dest = drive_out / Path(out).name
            shutil.copy2(out, dest)
            copied.append(str(dest))
        
        progress(1.0, desc="Done!")
        msg = f"[OK] Video ready!\nFiles:\n" + "\n".join(f"- {c}" for c in copied)
        msg += f"\n\nFolder: {drive_out}"
        return msg, copied[0] if copied else None, gr.update(visible=bool(copied))
    except Exception as e:
        traceback.print_exc()
        return f"[ERROR] {e}", None, gr.update(visible=False)

# Gradio UI
with gr.Blocks(title="VidCraft", theme=gr.themes.Soft(), css="""
.main {max-width: 900px; margin: auto}
.footer {text-align: center; color: #666; padding: 20px;}
""") as demo:
    gr.HTML("""
    <div style='text-align:center; padding:20px'>
      <h1>VidCraft</h1>
      <p style='color:#666'>AI Storytelling Video Generator -- Free, runs on Hugging Face GPU</p>
    </div>
    """)
    
    with gr.Row(equal_height=False):
        with gr.Column(scale=3, min_width=500):
            gr.Markdown("### Video Configuration")
            topic = gr.Textbox(label="Topic / Game", value="Minecraft", placeholder="e.g., Minecraft, Elden Ring, Valorant")
            with gr.Row():
                template = gr.Dropdown(label="Story Template", choices=TEMPLATES, value="road_to_subs")
                style = gr.Dropdown(label="Animation Style", choices=STYLES, value="stickman_minimal")
            formats = gr.CheckboxGroup(label="Output Formats", choices=FORMATS, value=["youtube_long", "youtube_shorts"])
            with gr.Row():
                tts_engine = gr.Dropdown(label="Narrator Voice", choices=TTS_LIST, value="piper_male")
                channel_id = gr.Textbox(label="Channel ID (folder)", value="my_gaming_channel", placeholder="lowercase, no spaces")
            with gr.Accordion("Advanced (optional)", open=False):
                custom_title = gr.Textbox(label="Custom Title", placeholder="Override auto title")
                custom_desc = gr.Textbox(label="Custom Description", placeholder="Override auto description", lines=2)
                custom_tags = gr.Textbox(label="Extra Tags (comma-separated)", placeholder="gaming, tutorial, viral")
            generate_btn = gr.Button("Generate Video", variant="primary", size="lg")
            
            gr.Markdown("### Templates Quick Reference")
            gr.Dataframe(
                headers=["Template", "Beats", "Duration", "Best Style"],
                value=[
                    ["Road to Subs", "Hook->Series->Deep Dive->Story->System->Results", "8-10 min", "stickman_minimal"],
                    ["How I Grew", "Hook->Baseline->Format 1/2/3->Why Works", "6-8 min", "synctoon_default"],
                    ["Burnout", "Breakdown->Grind->Signs->Crash->Recovery", "5-7 min", "stickman_ghibli"],
                    ["Gamer to Creator", "Setup->Start->First Vid->Skills->$->Quit", "7-9 min", "stickman_pixel"],
                    ["Viral Video", "Result->Before->Breakdown->48hr->Steal This", "3-5 min", "stickman_meme"],
                    ["Day in Life", "Schedule->5-9AM->9-2PM->2-6PM->6-11PM", "2-3 min", "stickman_pixel"],
                    ["Earnings Reveal", "Number->Disclaimers->AdSense->Sponsors->Total", "3-5 min", "manim_edu"],
                    ["Quit Job", "Letter->Safety Net->Leap->Month 1->6 Mo->Advice", "8-10 min", "anime_cinematic"],
                ],
                interactive=False, wrap=True, column_widths=["15%", "40%", "15%", "30%"]
            )
        
        with gr.Column(scale=2, min_width=300):
            gr.Markdown("### Status")
            status = gr.Markdown("Ready. Fill form and click Generate Video.")
            video_preview = gr.Video(label="Preview", visible=False)
            
            gr.Markdown("### Style Guide")
            gr.Markdown("""
**Fast (CPU, ~0.5 min/video min):**
- stickman_minimal -- Clean, comedy, educational
- stickman_pixel -- Retro gaming, dev logs
- stickman_meme -- Reactions, viral shorts
- stickman_caveman -- Primal humor, fails
- stickman_rubber_hose -- Nostalgia, wholesome
- stickman_ghibli -- Emotional, reflection
- synctoon_default -- 2D talking head, character-driven
- manim_edu -- Charts, analytics, strategy

**GPU (T4, ~3-15 min/video min):**
- anime_cinematic -- Cinematic, AnimateDiff+LoRA
- flux_consistent -- Storyboards, FLUX.2 Klein

**Voices:**
- piper_male -- Deep, authoritative, fast (CPU)
- piper_male_fast -- 1.15x speed
- bark_expressive -- Emotional, varied (GPU)
- kokoro_clean -- Clean, neutral (CPU)
""")
            
            gr.Markdown("### Output Location")
            gr.Code("Output saved to persistent storage on Hugging Face Space", language='text')
    
    def on_gen(topic, template, style, formats, tts_engine, channel_id, custom_title, custom_desc, custom_tags):
        tags = [t.strip() for t in custom_tags.split(",") if t.strip()] if custom_tags else []
        return generate(topic, template, style, formats, tts_engine, channel_id, custom_title, custom_desc, tags)
    
    generate_btn.click(
        fn=on_gen,
        inputs=[topic, template, style, formats, tts_engine, channel_id, custom_title, custom_desc, custom_tags],
        outputs=[status, video_preview, video_preview],
        show_progress=True,
    )
    
    gr.HTML("<div class='footer'>VidCraft -- Free AI Video Generator -- Powered by Hugging Face Spaces</div>")

if __name__ == "__main__":
    demo.launch(server_name="0.0.0.0", server_port=7860)