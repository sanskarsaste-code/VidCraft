"""VidCraft Web UI - Local server like StreamZop. Run: python -m vidcraft.web"""
from fastapi import FastAPI, Form, BackgroundTasks, HTTPException
from fastapi.responses import HTMLResponse, FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from starlette.requests import Request
import uvicorn
import webbrowser
import threading
import time
import os
import shutil
from pathlib import Path
import uuid
import json

# Import VidCraft core
import sys
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))
from vidcraft import create_video, AnimationStyle, VideoFormat, TTSEngine
from vidcraft.config import ANIMATION_STYLES, TTS_ENGINES, VIDEO_TEMPLATES

app = FastAPI(title="VidCraft Video Generator")

# Setup paths
BASE_DIR = Path(__file__).parent
TEMPLATES_DIR = BASE_DIR / "templates"
STATIC_DIR = BASE_DIR / "static"
OUTPUT_DIR = Path.home() / "VidCraft_Output"
OUTPUT_DIR.mkdir(exist_ok=True)

# Mount static files
app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")
templates = Jinja2Templates(directory=TEMPLATES_DIR)

# Job storage (in-memory for simplicity)
jobs = {}

# Options for UI
TEMPLATE_OPTIONS = [(t.replace('_', ' ').title(), t) for t in VIDEO_TEMPLATES.keys()]
STYLE_OPTIONS = [(s.name, s.value) for s in AnimationStyle]
FORMAT_OPTIONS = [(f.value.replace('_', ' ').title(), f.value) for f in VideoFormat]
TTS_OPTIONS = [(k.replace('_', ' ').title(), k) for k in TTS_ENGINES.keys()]

@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse("index.html", {
        "request": request,
        "templates": TEMPLATE_OPTIONS,
        "styles": STYLE_OPTIONS,
        "formats": FORMAT_OPTIONS,
        "tts_options": TTS_OPTIONS,
    })

@app.post("/generate")
async def generate_video(
    background_tasks: BackgroundTasks,
    topic: str = Form(...),
    template: str = Form(...),
    style: str = Form(...),
    formats: str = Form(...),  # JSON array string
    tts_engine: str = Form(...),
    channel_id: str = Form(...),
    custom_title: str = Form(""),
    custom_desc: str = Form(""),
    custom_tags: str = Form(""),
):
    if not topic.strip():
        raise HTTPException(400, "Topic is required")
    
    format_list = json.loads(formats)
    if not format_list:
        raise HTTPException(400, "Select at least one format")
    
    job_id = str(uuid.uuid8())[:8]
    jobs[job_id] = {"status": "starting", "progress": 0, "message": "Initializing...", "outputs": []}
    
    background_tasks.add_task(run_generation, job_id, topic, template, style, format_list, tts_engine, channel_id, custom_title, custom_desc, custom_tags)
    
    return {"job_id": job_id}

@app.get("/status/{job_id}")
async def job_status(job_id: str):
    if job_id not in jobs:
        raise HTTPException(404, "Job not found")
    return jobs[job_id]

@app.get("/download/{job_id}/{filename}")
async def download_file(job_id: str, filename: str):
    job = jobs.get(job_id)
    if not job:
        raise HTTPException(404, "Job not found")
    for out in job.get("outputs", []):
        if Path(out).name == filename:
            return FileResponse(out, filename=filename)
    raise HTTPException(404, "File not found")

def run_generation(job_id, topic, template, style, formats, tts_engine, channel_id, custom_title, custom_desc, custom_tags):
    try:
        job = jobs[job_id]
        
        def progress_cb(p, msg):
            job["progress"] = int(p * 100)
            job["message"] = msg
        
        job["status"] = "running"
        progress_cb(0.05, "Generating script...")
        
        anim_style = AnimationStyle(style)
        output_formats = [VideoFormat(f) for f in formats]
        
        tts_map = {
            "piper_male": TTSEngine.PIPER,
            "piper_male_fast": TTSEngine.PIPER,
            "bark_expressive": TTSEngine.BARK,
            "kokoro_clean": getattr(TTSEngine, "KOKORO", TTSEngine.PIPER),
        }
        tts_enum = tts_map.get(tts_engine, TTSEngine.PIPER)
        
        tags = [t.strip() for t in custom_tags.split(",") if t.strip()] if custom_tags else []
        
        outputs = create_video(
            topic=topic,
            template_id=template,
            animation_style=anim_style,
            channel_id=channel_id,
            output_formats=output_formats,
            tts_engine=tts_enum,
            progress_callback=progress_cb,
        )
        
        # Copy to output directory
        job_dir = OUTPUT_DIR / channel_id / template / job_id
        job_dir.mkdir(parents=True, exist_ok=True)
        
        copied = []
        for out in outputs:
            dest = job_dir / Path(out).name
            shutil.copy2(out, dest)
            copied.append(str(dest))
        
        job["status"] = "complete"
        job["progress"] = 100
        job["message"] = "Video generation complete!"
        job["outputs"] = copied
        job["output_dir"] = str(job_dir)
        
    except Exception as e:
        import traceback
        traceback.print_exc()
        jobs[job_id]["status"] = "error"
        jobs[job_id]["message"] = f"Error: {str(e)}"

def open_browser():
    time.sleep(1.5)
    webbrowser.open("http://localhost:8765")

def main():
    print("=" * 50)
    print("VidCraft Video Generator")
    print("=" * 50)
    print(f"Output folder: {OUTPUT_DIR}")
    print("Starting server at http://localhost:8765")
    print("Opening browser...")
    print("=" * 50)
    
    threading.Thread(target=open_browser, daemon=True).start()
    uvicorn.run(app, host="0.0.0.0", port=8765, log_level="warning")

if __name__ == "__main__":
    main()