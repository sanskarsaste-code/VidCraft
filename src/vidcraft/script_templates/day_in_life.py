"""
Day in Life Template
Vertical series format. "5 AM edit. 2 PM record. 11 PM upload."
"""

from typing import List, Dict, Optional
from .base import BaseTemplate, ScriptSegment


class DayInLifeTemplate(BaseTemplate):
    TEMPLATE_ID = "day_in_life"
    NAME = "Day in the Life: Gaming Creator"
    DESCRIPTION = "Vertical/Shorts series. Fast cuts, relatable, bingeable. 2-3 min long-form, 60-90s shorts."
    DEFAULT_DURATION_SEC = 180  # 3 min
    SHORTS_DURATION_SEC = 90    # 1.5 min
    RECOMMENDED_STYLES = ["stickman_pixel", "stickman_minimal", "synctoon_default"]
    DEFAULT_CHARACTERS = ["alex", "sam"]
    
    BEAT_STRUCTURE = [
        {"id": "hook", "name": "The Schedule Reveal", "duration_pct": 0.08, "required": True},
        {"id": "morning", "name": "5 AM - 9 AM (Deep Work)", "duration_pct": 0.20, "required": True},
        {"id": "midday", "name": "9 AM - 2 PM (Record + Admin)", "duration_pct": 0.20, "required": True},
        {"id": "afternoon", "name": "2 PM - 6 PM (Edit + Thumbnails)", "duration_pct": 0.20, "required": True},
        {"id": "evening", "name": "6 PM - 11 PM (Publish + Engage)", "duration_pct": 0.18, "required": True},
        {"id": "reality", "name": "The Parts Nobody Shows", "duration_pct": 0.10, "required": True},
        {"id": "cta", "name": "CTA", "duration_pct": 0.04, "required": True},
    ]
    
    def generate_hook(self) -> str:
        return (
            f"5 AM wake up. 11 PM publish. Every day. "
            f"Here's the REAL schedule of a {self.topic} creator at 50k subs — "
            f"including the parts nobody posts on Instagram."
        )
    
    def generate_title(self) -> str:
        return f"Day in the Life: {self.topic} Creator (50k Subs Reality)"
    
    def generate_segments(self) -> List[ScriptSegment]:
        durations = self._allocate_durations()
        segments = []
        
        beat_data = [
            {
                "id": "hook",
                "title": "The Schedule Reveal",
                "content": self.generate_hook(),
                "characters": ["alex"],
                "location": "bedroom",
                "emotion": "energetic",
                "visual_notes": "Schedule graphic sliding in, 5 AM alarm, split screen day/night",
                "audio_cues": ["alarm_5am", "schedule_slide", "upbeat_intro"],
            },
            {
                "id": "morning",
                "title": "5 AM - 9 AM (Deep Work)",
                "content": (
                    "5:00 AM: Alarm. No snooze. Water. Stretch. "
                    "5:30 AM: Deep work block — scripting. No phone. No email. "
                    "7:00 AM: Gym/Walk. Brain needs blood flow. "
                    "8:00 AM: Breakfast + emails (batched). "
                    "8:30 AM: Thumbnail concepts in Figma. 3 options per video."
                ),
                "characters": ["alex"],
                "location": "bedroom_then_gym_then_desk",
                "emotion": "disciplined",
                "visual_notes": "Fast cuts: alarm, water, laptop, gym, figma thumbnails, timer",
                "audio_cues": ["timer_tick", "gym_ambient", "figma_clicks", "keyboard_fast"],
            },
            {
                "id": "midday",
                "title": "9 AM - 2 PM (Record + Admin)",
                "content": (
                    "9:00 AM: Setup check. Audio levels. Lighting. Game capture. "
                    "9:30 AM: Record main video. 2-3 takes max. Perfectionism kills consistency. "
                    "11:30 AM: Record Shorts batch (3-5 in 30 min). Same setup, vertical. "
                    "12:00 PM: Lunch AWAY from desk. Mandatory. "
                    "12:30 PM: Admin — sponsors, invoices, editor feedback, community posts."
                ),
                "characters": ["alex", "sam"],
                "location": "desk_setup",
                "emotion": "productive",
                "visual_notes": "Recording light on, multiple takes counter, shorts batch, lunch break, laptop admin",
                "audio_cues": ["recording_beep", "take_counter", "lunch_chime", "email_batch"],
            },
            {
                "id": "afternoon",
                "title": "2 PM - 6 PM (Edit + Thumbnails)",
                "content": (
                    "2:00 PM: Rough cut send to editor. Notes: 'Cut silence. Keep energy. Timestamp 3:42 = joke.' "
                    "3:00 PM: Thumbnail finalize. A/B test in TubeBuddy. "
                    "4:00 PM: Title + Description + Tags + Timestamps + Cards + End screen. "
                    "5:00 PM: Shorts edit — captions, hooks, loops. Schedule 3 days out. "
                    "5:30 PM: Review editor's cut. 2 revision max. Approve or 'fix this one thing.'"
                ),
                "characters": ["alex", "sam"],
                "location": "desk_setup",
                "emotion": "focused",
                "visual_notes": "DaVinci timeline, thumbnail A/B, metadata checklist, shorts vertical edits",
                "audio_cues": ["timeline_scrub", "ab_test", "checklist_tick", "shorts_vertical"],
            },
            {
                "id": "evening",
                "title": "6 PM - 11 PM (Publish + Engage)",
                "content": (
                    "6:00 PM: Publish. First 30 min: reply to EVERY comment. "
                    "7:00 PM: Discord community — voice chat, Q&A, game with subs. "
                    "9:00 PM: Analytics check (first hour). CTR > 5%? Good. < 3%? Thumbnail swap. "
                    "10:00 PM: Next day prep. Script outline. Thumbnail brief. "
                    "11:00 PM: Shutdown ritual. Laptop CLOSED. Read. Sleep."
                ),
                "characters": ["alex"],
                "location": "desk_setup_then_bed",
                "emotion": "balanced",
                "visual_notes": "Publish button, comment replies, discord voice, analytics, laptop close, book",
                "audio_cues": ["publish_pop", "comment_replies", "discord_voice", "analytics_check", "laptop_close", "page_turn"],
            },
            {
                "id": "reality",
                "title": "The Parts Nobody Shows",
                "content": (
                    "The 3 AM panic about rent. "
                    "The video that flopped after 20 hours editing. "
                    "The sponsor who ghosted after free work. "
                    "The comment that ruined your day: 'You've gotten worse.' "
                    "The weeks you want to quit. "
                    "The months you DO quit mentally but keep posting. "
                    "This IS the job. The highlights are 10%. The grind is 90%."
                ),
                "characters": ["alex"],
                "location": "desk_setup",
                "emotion": "honest",
                "visual_notes": "Montage of low moments: rent notice, flop analytics, ghost email, mean comment, bed",
                "audio_cues": ["somber_piano", "rent_paper", "flop_sound", "ghost_echo", "mean_comment", "bed_springs"],
            },
            {
                "id": "cta",
                "title": "CTA",
                "content": (
                    "Comment your wake-up time. I'll tell you if you're crazy or disciplined. "
                    "Next: 'How I Edit {self.topic} Videos in 30 Min.' Sub for the real creator life."
                ),
                "characters": ["alex"],
                "location": "desk_setup",
                "emotion": "playful",
                "visual_notes": "Comment prompt, wake-up poll, next video, subscribe",
                "audio_cues": ["comment_pop", "poll_vote", "outro_music"],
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


__all__ = ["DayInLifeTemplate"]