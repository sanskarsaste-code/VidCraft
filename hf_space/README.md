---
title: VidCraft - AI Storytelling Video Generator
emoji: 🎬
colorFrom: blue
colorTo: purple
sdk: gradio
sdk_version: 4.0.0
app_file: app.py
pinned: false
license: mit
---

# VidCraft - AI Storytelling Video Generator

**Free, cloud-hosted video generator for viral gaming/creator story videos**

## Features

✅ **Consistent characters** across videos (channel identity)  
✅ **10 animation styles** (stickman, synctoon, anime, FLUX)  
✅ **Male narrator TTS** (Piper, Bark, Kokoro)  
✅ **Full sound design** (SFX + music + voice)  
✅ **5-10 min long-form** + **2-3 min shorts/reels**  
✅ **Runs on free Hugging Face T4 GPU**  
✅ **No paid APIs required**  
✅ **Works 24/7** - your PC can be off  

## Templates

| Template | Beats | Duration | Best Style |
|----------|-------|----------|------------|
| Road to Subs | Hook→Series→Deep Dive→Story→System→Results | 8-10 min | stickman_minimal |
| How I Grew | Hook→Baseline→Format 1/2/3→Why Works | 6-8 min | synctoon_default |
| Burnout | Breakdown→Grind→Signs→Crash→Recovery | 5-7 min | stickman_ghibli |
| Gamer to Creator | Setup→Start→First Vid→Skills→$→Quit | 7-9 min | stickman_pixel |
| Viral Video | Result→Before→Breakdown→48hr→Steal This | 3-5 min | stickman_meme |
| Day in Life | Schedule→5-9AM→9-2PM→2-6PM→6-11PM | 2-3 min | stickman_pixel |
| Earnings Reveal | Number→Disclaimers→AdSense→Sponsors→Total | 3-5 min | manim_edu |
| Quit Job | Letter→Safety Net→Leap→Month 1→6 Mo→Advice | 8-10 min | anime_cinematic |

## Styles

**Fast (CPU):** `stickman_minimal`, `stickman_pixel`, `stickman_meme`, `stickman_caveman`, `stickman_rubber_hose`, `stickman_ghibli`, `synctoon_default`, `manim_edu`

**GPU (T4):** `anime_cinematic` (AnimateDiff+LoRA), `flux_consistent` (FLUX.2 Klein)

## Voices

- `piper_male` - Deep, authoritative, fast (CPU)
- `piper_male_fast` - 1.15x speed
- `bark_expressive` - Emotional, varied (GPU)
- `kokoro_clean` - Clean, neutral (CPU)

## Output

Videos saved to persistent storage on the Space. Download from the UI after generation.

## Local Development

```bash
pip install -r requirements.txt
python app.py
```

## Deployment

This Space auto-deploys from GitHub. Push to main → rebuilds automatically.

## License

MIT License - Free for commercial use.