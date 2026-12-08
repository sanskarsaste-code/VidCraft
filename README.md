# VidCraft

**Free AI Storytelling Video Generator for Gaming & Creator Content**

Create viral YouTube/Instagram videos with consistent characters, professional sound design, and multiple animation styles — all running on free tools (Google Colab + GitHub).

## ✨ Features

| Feature | Description |
|---------|-------------|
| **Consistent Characters** | Alex, Sam, Jordan, Casey — same look, voice, personality across all videos |
| **8 Viral Templates** | Growth journey, burnout, gamer→creator, viral breakdown, day-in-life, earnings, quit job, educational |
| **10 Animation Styles** | Stickman (6 variants), Synctoon 2D, Anime (AnimateDiff), FLUX panels, Manim educational |
| **Male Narrator TTS** | Piper (fast, CPU), Bark (expressive, GPU), Kokoro (clean, CPU) |
| **Full Sound Design** | Narration + genre music + contextual SFX + auto-ducking + -14 LUFS normalization |
| **Multi-Format Output** | 16:9 long-form (5-10 min) + 9:16 shorts/reels/TikTok (2-3 min) from single generation |
| **Free Infrastructure** | Runs on Google Colab T4 GPU, stores to Google Drive, no paid APIs |
| **Open Source** | MIT license, Apache-2.0 dependencies, fully extensible |

## 🎬 Example Videos

| Template | Style | Duration | Vibe |
|----------|-------|----------|------|
| `road_to_subs` | Minimal stickman | 8 min | "How I hit 100k subs" |
| `burnout` | Ghibli stickman | 6 min | "I posted daily for 400 days and broke" |
| `gamer_to_creator` | Pixel art | 7 min | "From PS4 to full-time" |
| `viral_video` | Meme stickman | 4 min | "The video that changed everything" |
| `day_in_life` | Pixel art | 2 min (vertical) | "5 AM edit, 2 PM record, 11 PM upload" |
| `earnings_reveal` | Manim charts | 4 min | "AdSense + sponsors + merch = ?" |
| `quit_job` | Anime cinematic | 9 min | "I quit my $100k job for YouTube" |
| `how_i_grew` | Synctoon + charts | 6 min | "The exact 3 formats that worked" |

## 🚀 Quick Start

### Option 1: Google Colab (Recommended)
[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/YOUR_USERNAME/vidcraft/blob/main/colab/vidcraft_colab.ipynb)

1. Open the notebook
2. Run all cells
3. Connect Google Drive
4. Configure your video in Cell 4
5. Execute Cell 5 — done!

### Option 2: Local CLI
```bash
git clone https://github.com/YOUR_USERNAME/vidcraft.git
cd vidcraft
pip install -e .
vidcraft create "Minecraft" road_to_subs --style stickman_minimal --format youtube_long youtube_shorts
```

## 📦 Installation

```bash
# Core (CPU-only, fast)
pip install -e .

# With GPU styles (AnimateDiff, FLUX)
pip install -e .[gpu]

# With Bark TTS (expressive, GPU)
pip install -e .[bark]

# Full development
pip install -e .[full]
```

## 🎯 Usage

### CLI Commands
```bash
# Create a video
vidcraft create "Elden Ring" gamer_to_creator --style stickman_pixel --format youtube_long youtube_shorts

# Preview script without rendering
vidcraft create "Valorant" viral_video --dry-run

# List options
vidcraft list-templates
vidcraft list-styles
vidcraft list-tts
vidcraft list-characters

# Initialize new channel project
vidcraft init --channel my_channel
```

### Python API
```python
from vidcraft import create_video, AnimationStyle, VideoFormat, TTSEngine

outputs = create_video(
    topic="Minecraft",
    template_id="road_to_subs",
    animation_style=AnimationStyle.STICKMAN_MINIMAL,
    channel_id="my_channel",
    output_formats=[VideoFormat.YOUTUBE_LONG, VideoFormat.YOUTUBE_SHORTS],
    tts_engine=TTSEngine.PIPER_MALE,
)
```

### Colab Notebook
Configure in Cell 4:
```python
CONFIG = {
    "topic": "Your Game",
    "template": "road_to_subs",
    "animation_style": "stickman_minimal",
    "formats": ["youtube_long", "youtube_shorts"],
    "tts_engine": "piper_male",
    "channel_id": "your_channel",
}
```

## 🎨 Animation Styles

| Style | Pipeline | GPU | Speed | Best For |
|-------|----------|-----|-------|----------|
| `stickman_minimal` | Stickman | ❌ | 0.5 min/min | Comedy, educational, fast |
| `stickman_pixel` | Stickman | ❌ | 0.5 min/min | Gaming, retro, dev logs |
| `stickman_meme` | Stickman | ❌ | 0.5 min/min | Reactions, viral shorts |
| `stickman_caveman` | Stickman | ❌ | 0.5 min/min | Primal humor, gaming fails |
| `stickman_rubber_hose` | Stickman | ❌ | 0.5 min/min | Nostalgia, wholesome |
| `stickman_ghibli` | Stickman | ❌ | 0.5 min/min | Emotional, burnout, reflection |
| `synctoon_default` | Synctoon | ❌ | 2 min/min | Talking head, character-driven |
| `anime_cinematic` | AnimateDiff+LoRA | ✅ | 15 min/min | Cinematic, high production |
| `flux_consistent` | FLUX.2 Klein | ✅ | 3 min/min | Storyboards, comic style |
| `manim_edu` | Manim | ❌ | 5 min/min | Analytics, charts, strategy |

## 🎭 Characters (Channel Identity)

| ID | Name | Role | Archetype | Voice |
|----|------|------|-----------|-------|
| `alex` | Alex | Protagonist | The Grinder | Deep male (Piper lessac) |
| `sam` | Sam | Co-protagonist | The Strategist | Same base, higher pitch |
| `jordan` | Jordan | Mentor | The Vet | Same base, warmer |
| `casey` | Casey | Rival | The Natural | Same base, confident |

**Consistency guaranteed:** Visual traits, voice profiles, LoRA weights, and Synctoon layers persist across all videos.

## 🔊 Sound Design

- **Narration**: Deep male creator voice (Piper `en_US-lessac-medium`)
- **Music**: Genre-matched (synthwave, lofi, chiptune, ambient, corporate, phonk)
- **SFX**: Context-aware (UI, gaming, ambient, emotional, transitions, stingers)
- **Processing**: Auto-ducking, -14 LUFS normalization, 48kHz/24-bit output

## 📁 Output Structure

```
vidcraft_output/channel_template/
├── video_youtube_long.mp4      # 1920x1080, 16:9
├── video_youtube_shorts.mp4    # 1080x1920, 9:16
├── video_instagram_reels.mp4   # 1080x1920, 9:16
├── video_tiktok.mp4            # 1080x1920, 9:16
├── thumbnail.jpg               # 1280x720
├── metadata.json               # Title, description, tags, timestamps
└── upload.txt                  # Ready for YouTube Studio
```

## 🛠️ Architecture

```
vidcraft/
├── src/vidcraft/
│   ├── __init__.py           # Public API
│   ├── __main__.py           # CLI entry
│   ├── config.py             # All constants, styles, characters
│   ├── script_templates/     # 8 viral script templates
│   │   ├── base.py           # BaseTemplate, ScriptSegment
│   │   ├── road_to_subs.py
│   │   ├── how_i_grew.py
│   │   ├── burnout.py
│   │   ├── gamer_to_creator.py
│   │   ├── viral_video.py
│   │   ├── day_in_life.py
│   │   ├── earnings_reveal.py
│   │   └── quit_job.py
│   ├── characters.py         # Character identity system
│   ├── animation.py          # Animation pipelines
│   ├── audio.py              # TTS, SFX, music, mixing
│   └── compose.py            # Orchestrator: script→anim→audio→video
├── colab/
│   └── vidcraft_colab.ipynb  # Google Colab notebook
├── requirements.txt
├── pyproject.toml
└── README.md
```

## 🔬 Research-Based Templates

Templates derived from analysis of viral creator content:
- **YouTube "4 APAC Creators 10M Subs"** — series format works
- **Viking Media "Zero to 100k"** — vulnerability + systems
- **1of10 Media** — "Result first" hook structure
- **Rumjahn Substack** — 376M impressions across 12 accounts
- **@funsizewanderer, @stobblesmc** — vertical series formats

## 🤝 Contributing

1. Fork & clone
2. Add template in `script_templates/`
3. Add style in `config.py` + `animation.py`
4. Test with `vidcraft create "test" your_template --dry-run`
5. PR welcome!

Areas needed:
- New script templates
- Animation style integrations
- TTS engine wrappers
- Character LoRA training scripts
- Thumbnail generation
- Premiere/Resolve XML export

## 📄 License

MIT License — free for commercial use.

Built with:
- [stickman-video-director](https://github.com/kaomei/stickman-video-director) (Apache-2.0)
- [synctoon](https://github.com/Automate-Animation/synctoon) (MIT)
- [FLUX.2](https://github.com/black-forest-labs/flux) (Apache-2.0)
- [Piper TTS](https://github.com/rhasspy/piper) (MIT)
- [Kokoro](https://github.com/hexgrad/kokoro) (Apache-2.0)

## 📞 Support

- **Issues**: [GitHub Issues](https://github.com/YOUR_USERNAME/vidcraft/issues)
- **Discussions**: [GitHub Discussions](https://github.com/YOUR_USERNAME/vidcraft/discussions)
- **Email**: vidcraft@example.com

---

**Made with ❤️ for creators who want to tell stories, not fight tools.**