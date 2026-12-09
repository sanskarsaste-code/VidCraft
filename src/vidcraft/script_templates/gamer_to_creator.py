"""
Gamer to Creator Template
"My setup: a PS4 and a dream" - Aspirational journey format
"""

from typing import List, Dict, Optional
from .base import BaseTemplate, ScriptSegment


class GamerToCreatorTemplate(BaseTemplate):
    TEMPLATE_ID = "gamer_to_creator"
    NAME = "From Gamer to Full-Time Creator"
    DESCRIPTION = "Aspirational journey. Relatable start (basic gear), clear progression, inspirational."
    DEFAULT_DURATION_SEC = 540  # 9 min
    SHORTS_DURATION_SEC = 120   # 2 min
    RECOMMENDED_STYLES = ["stickman_pixel", "synctoon_default", "anime_cinematic"]
    DEFAULT_CHARACTERS = ["alex", "jordan", "casey"]
    
    BEAT_STRUCTURE = [
        {"id": "hook", "name": "The Setup", "duration_pct": 0.05, "required": True},
        {"id": "the_start", "name": "Where I Started", "duration_pct": 0.12, "required": True},
        {"id": "first_video", "name": "First Video Reality", "duration_pct": 0.10, "required": True},
        {"id": "skill_gaps", "name": "The Skills I Had to Learn", "duration_pct": 0.18, "required": True},
        {"id": "first_money", "name": "First Dollar Online", "duration_pct": 0.12, "required": True},
        {"id": "quitting_job", "name": "The Day I Quit", "duration_pct": 0.12, "required": True},
        {"id": "gear_evolution", "name": "Gear Evolution (Visual)", "duration_pct": 0.10, "required": True},
        {"id": "advice", "name": "Start With What You Have", "duration_pct": 0.08, "required": True},
        {"id": "cta", "name": "CTA", "duration_pct": 0.03, "required": True},
    ]
    
    def generate_hook(self) -> str:
        return (
            f"PS4. $30 headset. OBS. Zero editing skills. That was my setup 2 years ago. "
            f"Today: full-time {self.topic} creator, 150k subs, studio lease signed. "
            f"No rich parents. No viral lucky break. Just a stupid amount of consistency. "
            f"Here's the exact path — so you can copy it."
        )
    
    def generate_title(self) -> str:
        return f"From PS4 Gamer to Full-Time {self.topic} Creator (2 Year Journey)"
    
    def generate_segments(self) -> List[ScriptSegment]:
        durations = self._allocate_durations()
        segments = []
        
        beat_data = [
            {
                "id": "hook",
                "title": "The Hook",
                "content": self.generate_hook(),
                "characters": ["alex"],
                "location": "desk_setup",
                "emotion": "confident",
                "visual_notes": "Split: PS4 setup vs current studio, gear evolution timeline",
                "audio_cues": ["whoosh_transition", "level_up", "stinger"],
            },
            {
                "id": "the_start",
                "title": "Where I Started",
                "content": (
                    f"2019: College dropout. Retail job. {self.topic} was my escape. "
                    f"PS4 slim, hand-me-down monitor, $30 headset with mic peaking. "
                    f"Knew every {self.topic} mechanic, every patch note, every meta shift. "
                    f"Watched creators: 'I could do that.' Didn't. For 2 years. "
                    f"Then pandemic hit. Laid off. 3 months severance. 'Now or never.'"
                ),
                "characters": ["alex"],
                "location": "bedroom_ps4",
                "emotion": "nostalgic",
                "visual_notes": "PS4 setup photo, layoff email, calendar with 'START' circled",
                "audio_cues": ["ps4_startup", "email_open", "calendar_mark", "determined_breath"],
            },
            {
                "id": "first_video",
                "title": "First Video Reality",
                "content": (
                    f"Video 1: '{self.topic} Beginner Tips.' Recorded on PS4 Share. Edited in... "
                    f"Windows Video Editor. 34 views. 2 subs (mom, friend). "
                    f"Video 2: Audio desynced. Video 3: Forgot to hit record for 10 min. "
                    f"Video 10: First 100 views. Comment: 'Finally someone explains [mechanic] simply.' "
                    f"That comment kept me going for 6 months."
                ),
                "characters": ["alex"],
                "location": "bedroom_ps4",
                "emotion": "humble",
                "visual_notes": "PS4 share factory, video editor crashes, first 100 views screenshot, comment highlight",
                "audio_cues": ["ps4_share_beep", "editor_crash", "notification_pop", "warm_chime"],
            },
            {
                "id": "skill_gaps",
                "title": "The Skills I Had to Learn",
                "content": (
                    "Skill 1: Thumbnails. Studied 100 top {self.topic} thumbnails. Photoshop trial. 500 attempts. "
                    "Skill 2: Editing. DaVinci Resolve (FREE). 40-hour tutorial marathon. "
                    "Skill 3: Scripting. Learned: Hook → Context → Journey → Climax → Lesson → CTA. "
                    "Skill 4: Audio. Bought $80 mic. Learned noise gate, compression, EQ. "
                    "Skill 5: Analytics. CTR, AVD, traffic sources. Data > ego. "
                    "Each skill: 2 weeks basics, 3 months competent, 1 year good."
                ),
                "characters": ["alex", "sam"],
                "location": "desk_setup",
                "emotion": "learning",
                "visual_notes": "Skill cards with progress bars, Photoshop/DaVinci screenshots, analytics dashboard",
                "audio_cues": ["skill_unlock", "progress_fill", "tutorial_fast_forward"],
            },
            {
                "id": "first_money",
                "title": "First Dollar Online",
                "content": (
                    "Month 8: $12.47 AdSense. Screenshot. Framed mentally. "
                    "Month 10: First sponsorship — {self.topic} mousepad company. $150 + free gear. "
                    "Month 12: $500/month. 'Side hustle' tax return filed. "
                    "Month 14: $2,000/month. Quit calculation: 3 months expenses saved? Yes. "
                    "3 months revenue > job salary? Yes. Channel growing? Yes. Resigned."
                ),
                "characters": ["alex", "sam"],
                "location": "desk_setup",
                "emotion": "milestone",
                "visual_notes": "Revenue graph climbing, sponsorship email, tax return, resignation letter",
                "audio_cues": ["cash_register", "email_swoosh", "stamp", "pen_sign"],
            },
            {
                "id": "quitting_job",
                "title": "The Day I Quit",
                "content": (
                    "Walked into manager's office. 'Two weeks.' "
                    "Manager: 'What's the new job?' Me: 'YouTube.' Silence. "
                    "'Okay. You were a good engineer.' "
                    "Last day: coworkers signed a {self.topic} mousepad. "
                    "Drove home. Sat at PS4 setup. Opened DaVinci. 'Now the real work starts.'"
                ),
                "characters": ["alex"],
                "location": "office_then_desk",
                "emotion": "surreal",
                "visual_notes": "Office goodbye, signed mousepad, drive home, PS4 setup now 'studio'",
                "audio_cues": ["office_ambient", "car_drive", "ps4_startup", "resolve_open"],
            },
            {
                "id": "gear_evolution",
                "title": "Gear Evolution (Visual Timeline)",
                "content": (
                    "Year 1: PS4 Share → $30 headset → Windows Editor → Phone light\n"
                    "Year 1.5: Capture card ($120) → Blue Yeti ($100) → DaVinci (Free) → Ring light ($40)\n"
                    "Year 2: PC build ($1,500) → SM7B ($400) → Key light ($200) → Editor hired\n"
                    "Year 2.5: Studio lease ($1,200/mo) → Team of 3 → Sponsor network → Course launch\n"
                    "Total invested: ~$4,000 over 2.5 years. ROI: Infinite. "
                    "GEAR DOESN'T MAKE THE CREATOR. CONSISTENCY DOES."
                ),
                "characters": ["alex"],
                "location": "desk_setup",
                "emotion": "emphatic",
                "visual_notes": "Gear timeline sliding, price tags, ROI counter, final message bold",
                "audio_cues": ["gear_slide", "price_tag", "roi_counter", "emphatic_hit"],
            },
            {
                "id": "advice",
                "title": "Start With What You Have",
                "content": (
                    f"Your phone records 4K. DaVinci is FREE. Canva is FREE. {self.topic} knowledge? PRICELESS. "
                    f"Every big {self.topic} creator started worse than you. "
                    f"The only difference: they posted. Tomorrow. And the next day. And the next. "
                    f"Your first 50 videos will suck. Post them anyway. "
                    f"Future you will thank present you for the reps."
                ),
                "characters": ["alex"],
                "location": "desk_setup",
                "emotion": "encouraging",
                "visual_notes": "Phone recording, DaVinci/Canva logos, 'POST ANYWAY' bold, future self wink",
                "audio_cues": ["phone_record", "free_stamp", "encouraging_chime"],
            },
            {
                "id": "cta",
                "title": "CTA",
                "content": (
                    "Comment your current setup. I'll roast it lovingly and tell you the ONE upgrade that matters. "
                    "Next: 'How I Edit {self.topic} Videos in 30 Minutes.' Subscribe. Let's build."
                ),
                "characters": ["alex"],
                "location": "desk_setup",
                "emotion": "playful",
                "visual_notes": "Comment prompt, roast preview, next video, subscribe",
                "audio_cues": ["comment_pop", "roast_sound", "outro_music"],
            },
        ]
        
        for i, beat in enumerate(beat_data):
            if i < len(durations):
                seg = ScriptSegment(
                    id=beat["id"],
                    title=beat["title"],
                    content=beat["content"],
                    duration_sec=durations[i],
                    characters=beat["characters"],
                    location=beat["location"],
                    emotion=beat["emotion"],
                    visual_notes=beat["visual_notes"],
                    audio_cues=beat["audio_cues"],
                )
                segments.append(seg)
        
        return segments


__all__ = ["GamerToCreatorTemplate"]