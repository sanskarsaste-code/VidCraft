"""
Burnout Template
"I posted daily for 400 days and broke" - Relatable vulnerability format
"""

from typing import List, Dict, Optional
from .base import BaseTemplate, ScriptSegment


class BurnoutTemplate(BaseTemplate):
    TEMPLATE_ID = "burnout"
    NAME = "My Worst Creator Burnout"
    DESCRIPTION = "Raw vulnerability. High engagement, comments, shares. Builds deep audience connection."
    DEFAULT_DURATION_SEC = 420  # 7 min
    SHORTS_DURATION_SEC = 90    # 1.5 min
    RECOMMENDED_STYLES = ["stickman_ghibli", "synctoon_default", "anime_cinematic"]
    DEFAULT_CHARACTERS = ["alex", "jordan", "sam"]
    
    BEAT_STRUCTURE = [
        {"id": "hook", "name": "The Breakdown", "duration_pct": 0.06, "required": True},
        {"id": "the_grind", "name": "The Grind That Broke Me", "duration_pct": 0.15, "required": True},
        {"id": "warning_signs", "name": "Signs I Ignored", "duration_pct": 0.15, "required": True},
        {"id": "the_crash", "name": "The Crash", "duration_pct": 0.15, "required": True},
        {"id": "recovery", "name": "How I Climbed Out", "duration_pct": 0.20, "required": True},
        {"id": "new_systems", "name": "Systems That Prevent It", "duration_pct": 0.15, "required": True},
        {"id": "message", "name": "To You Burning Out", "duration_pct": 0.08, "required": True},
        {"id": "cta", "name": "CTA", "duration_pct": 0.06, "required": True},
    ]
    
    def generate_hook(self) -> str:
        return (
            f"400 days straight. No breaks. {self.topic} videos every single day. "
            f"100k subs. $8k/month. And I couldn't get out of bed for two weeks. "
            f"This is what burnout actually looks like — and how I'm never letting it happen again."
        )
    
    def generate_title(self) -> str:
        return f"I Posted Daily for 400 Days and Broke (Burnout Recovery)"
    
    def generate_segments(self) -> List[ScriptSegment]:
        durations = self._allocate_durations()
        segments = []
        
        beat_data = [
            {
                "id": "hook",
                "title": "The Breakdown",
                "content": self.generate_hook(),
                "characters": ["alex"],
                "location": "bedroom",
                "emotion": "raw",
                "visual_notes": "Dark room, curtains drawn, Alex in bed, phone lighting face, 2-week timestamp",
                "audio_cues": ["ambient_silence", "phone_buzz", "heavy_breathing"],
            },
            {
                "id": "the_grind",
                "title": "The Grind That Broke Me",
                "content": (
                    f"Started {self.topic} channel: 'Consistency beats talent.' Took it literally. "
                    f"Day 1-100: Figure out format. Day 100-200: Optimize. Day 200-300: Scale. "
                    f"Day 300-400: Automate. But 'automate' meant I became the machine. "
                    f"4 AM edits. 6 AM records. 8 AM publishes. 10 PM plans. Repeat. "
                    f"No weekends. No sick days. No 'I don't feel like it.' The streak WAS the identity."
                ),
                "characters": ["alex"],
                "location": "desk_setup",
                "emotion": "driven",
                "visual_notes": "Calendar 400 days green, timelapse of recording/editing, streak counter",
                "audio_cues": ["calendar_fill", "fast_keyboard", "streak_sound", "machine_hum"],
            },
            {
                "id": "warning_signs",
                "title": "Signs I Ignored",
                "content": (
                    "Month 10: Waking up at 3 AM thinking about thumbnail CTR. "
                    "Month 11: Couldn't play {self.topic} for fun — only for content. "
                    "Month 12: Friend's wedding — checked analytics during vows. "
                    "Month 13: Physical symptoms. Chest tightness. Jaw tension. Insomnia. "
                    "Doctor: 'Stress.' Me: 'I'll sleep when I hit 200k.' "
                    "The algorithm doesn't care about your health. Only you do."
                ),
                "characters": ["alex", "sam"],
                "location": "various",
                "emotion": "regretful",
                "visual_notes": "Warning signs as red flags on timeline, doctor note, wedding photo with phone",
                "audio_cues": ["alarm_subtle", "red_flag_wave", "heartbeat_irregular"],
            },
            {
                "id": "the_crash",
                "title": "The Crash",
                "content": (
                    f"Day 401. Video: '{self.topic} Update Reaction.' Standard video. 50k views. Fine. "
                    f"Day 402: Couldn't open Premiere. Hands shook. Vision blurred. "
                    f"Day 403: Didn't post. First miss in 400 days. Panic attack. "
                    f"Day 404-415: Bed. Dark. Phone off. Jordan came over. Made soup. Didn't ask. Just stayed. "
                    f"Sam handled comments: 'Alex is okay. Taking time.' Community: 'We'll wait.'"
                ),
                "characters": ["alex", "jordan", "sam"],
                "location": "bedroom",
                "emotion": "broken",
                "visual_notes": "Premiere crash, hands shaking, dark room sequence, Jordan cooking, Sam on laptop",
                "audio_cues": ["software_crash", "panic_breathing", "silence", "soup_simmer", "keyboard_gentle"],
            },
            {
                "id": "recovery",
                "title": "How I Climbed Out",
                "content": (
                    "Week 3: 10 minutes {self.topic} — no recording. Just playing. Felt... good. "
                    "Week 4: One video. No script. No thumbnail stress. 'Why I Stopped.' 200k views. "
                    "Week 5: New rule — 4 days on, 3 days OFF. Mandatory. Non-negotiable. "
                    "Week 6: Hired editor. $800/video. Best investment ever. "
                    "Week 8: First weekend OFF in 14 months. Went hiking. Didn't check phone."
                ),
                "characters": ["alex", "jordan", "sam"],
                "location": "various",
                "emotion": "healing",
                "visual_notes": "Gaming for fun, simple video, new schedule calendar, editor working, hiking",
                "audio_cues": ["game_peaceful", "calendar_new", "cash_register", "nature_ambient", "phone_silent"],
            },
            {
                "id": "new_systems",
                "title": "Systems That Prevent It",
                "content": (
                    "System 1: Hard stop. 6 PM = done. Laptop CLOSED. "
                    "System 2: Content calendar 4 weeks out. No 'what do I film tomorrow.' "
                    "System 3: Editor + thumbnail artist = I only record. "
                    "System 4: 'Fun Friday' — play {self.topic} with ZERO recording. "
                    "System 5: Monthly therapy. Non-negotiable business expense. "
                    "System 6: Income diversification. Sponsors, merch, memberships, course. Not just AdSense."
                ),
                "characters": ["alex", "sam"],
                "location": "desk_setup",
                "emotion": "structured",
                "visual_notes": "System cards with checkboxes, calendar with hard stops, team working",
                "audio_cues": ["checkbox_tick", "calendar_lock", "team_chatter", "peaceful_chime"],
            },
            {
                "id": "message",
                "title": "To You Burning Out",
                "content": (
                    "Your channel won't die if you miss a week. "
                    "Your subscribers don't own your health. "
                    "The algorithm will forget you in 48 hours — your body won't. "
                    "Take the break. The videos will be better after. "
                    "And if they're not? You're still YOU. That's what matters."
                ),
                "characters": ["alex"],
                "location": "desk_setup",
                "emotion": "compassionate",
                "visual_notes": "Direct to camera, warm light, hand on heart gesture",
                "audio_cues": ["soft_piano", "heartbeat_steady"],
            },
            {
                "id": "cta",
                "title": "CTA",
                "content": (
                    "Comment 'BREAK' if you're taking one this week. I'll personally reply. "
                    "Next video: 'How I Built a Team That Runs Without Me.' "
                    "Sub if you want the sustainable creator path. Not the martyr one."
                ),
                "characters": ["alex"],
                "location": "desk_setup",
                "emotion": "inviting",
                "visual_notes": "Comment prompt, next video, subscribe, newsletter link",
                "audio_cues": ["comment_pop", "outro_music"],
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


__all__ = ["BurnoutTemplate"]