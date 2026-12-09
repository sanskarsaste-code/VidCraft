"""
Quit My Job Template
"I quit my $80k job with $2k savings..." - Emotional journey format
"""

from typing import List, Dict, Optional
from .base import BaseTemplate, ScriptSegment


class QuitJobTemplate(BaseTemplate):
    TEMPLATE_ID = "quit_job"
    NAME = "I Quit My Job for YouTube"
    DESCRIPTION = "High-stakes emotional journey. Quitting job to pursue creator dream. Relatable vulnerability."
    DEFAULT_DURATION_SEC = 480  # 8 min
    SHORTS_DURATION_SEC = 120   # 2 min
    RECOMMENDED_STYLES = ["stickman_ghibli", "synctoon_default", "anime_cinematic"]
    DEFAULT_CHARACTERS = ["alex", "jordan", "sam"]
    
    BEAT_STRUCTURE = [
        {"id": "hook", "name": "The Hook", "duration_pct": 0.05, "required": True},
        {"id": "the_job", "name": "The Job I Left", "duration_pct": 0.10, "required": True},
        {"id": "the_decision", "name": "The Decision Moment", "duration_pct": 0.12, "required": True},
        {"id": "the_conversation", "name": "Telling People", "duration_pct": 0.10, "required": True},
        {"id": "first_months", "name": "The Reality Check (Months 1-3)", "duration_pct": 0.18, "required": True},
        {"id": "the_low_point", "name": "The Lowest Point", "duration_pct": 0.12, "required": True},
        {"id": "the_pivot", "name": "The Pivot That Saved Me", "duration_pct": 0.13, "required": True},
        {"id": "the_breakthrough", "name": "First Real Income", "duration_pct": 0.10, "required": True},
        {"id": "current_reality", "name": "Where I Am Now", "duration_pct": 0.07, "required": True},
        {"id": "advice", "name": "Advice for You", "duration_pct": 0.03, "required": True},
    ]
    
    def generate_hook(self) -> str:
        return (
            f"I quit my $75,000/year job with $2,347 in savings to make {self.topic} videos. "
            f"Everyone called me crazy. For 4 months, they were right. "
            f"Then one video changed everything. This is the honest story."
        )
    
    def generate_title(self) -> str:
        return f"I Quit My Job to Make {self.topic} Videos (The Honest Truth)"
    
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
                "emotion": "intense",
                "visual_notes": "Split: Corporate badge being placed in box vs YouTube plaque unboxing",
                "audio_cues": ["dramatic_hit", "heartbeat", "box_tape_rip"],
            },
            {
                "id": "the_job",
                "title": "The Job I Left",
                "content": (
                    f"Senior DevOps engineer. $75k base, 4% match, unlimited PTO, fully remote. "
                    f"On paper: dream job. In reality: 60-hour weeks, on-call rotations, "
                    f"building infrastructure for a product I didn't care about. "
                    f"I'd come home, play {self.topic} for 2 hours — the only time I felt alive — then sleep. Repeat."
                ),
                "characters": ["alex"],
                "location": "corporate_office",
                "emotion": "numb",
                "visual_notes": "Terminal windows, Slack notifications, clock ticking, gaming setup in corner",
                "audio_cues": ["keyboard_mechanical", "slack_notification", "fan_hum", "sigh"],
            },
            {
                "id": "the_decision",
                "title": "The Decision Moment",
                "content": (
                    f"Tuesday, 2 AM. {self.topic} update dropped. I was theory-crafting builds in a spreadsheet — "
                    f"more alive than any sprint planning. Realization hit: I'd rather fail at {self.topic} "
                    f"than succeed at this. Gave 2 weeks notice Friday. Manager: 'You're throwing away a career.' "
                    f"My reply: 'I'm building one.'"
                ),
                "characters": ["alex"],
                "location": "desk_setup",
                "emotion": "resolute",
                "visual_notes": "Resignation email draft, mouse hovering over Send, spreadsheet of {self.topic} builds",
                "audio_cues": ["mouse_click", "email_send", "deep_breath"],
            },
            {
                "id": "the_conversation",
                "title": "Telling People",
                "content": (
                    f"Parents: 'You have a MORTGAGE.' Partner: 'We'll figure it out.' "
                    f"Best friend: 'Can I edit for you?' (Now my full-time editor.) "
                    f"Coworkers: 'Bold.' 'Stupid.' 'Respect.' "
                    f"The ones who supported me? They're in my Discord now. The doubters? Still at that job."
                ),
                "characters": ["alex", "sam", "jordan"],
                "location": "various",
                "emotion": "mixed",
                "visual_notes": "Phone calls split screen, Discord messages, texts, varied reactions",
                "audio_cues": ["phone_ring", "discord_notification", "text_swoosh"],
            },
            {
                "id": "first_months",
                "title": "The Reality Check (Months 1-3)",
                "content": (
                    f"Month 1: 3 videos, 200 views each, $0.00. Ate rice beans to stretch savings. "
                    f"Month 2: 8 videos, 500 views, $12.47 AdSense. Applied to 40 jobs. Zero callbacks. "
                    f"Month 3: 12 videos, 1,200 views, $47. Rent due in 5 days. "
                    f"Realized: I was making CONTENT, not VIDEOS. Content fills space. Videos solve problems."
                ),
                "characters": ["alex"],
                "location": "desk_setup",
                "emotion": "desperate",
                "visual_notes": "Calendar X's, bank balance declining, rent notice, analytics flatline",
                "audio_cues": ["calendar_x", "bank_notification", "rent_knock", "silence"],
            },
            {
                "id": "the_low_point",
                "title": "The Lowest Point",
                "content": (
                    f"Day 97. $347 left. Landlord texted. I filmed a video: '{self.topic} - Why I'm Quitting YouTube.' "
                    f"Meant it as goodbye. Cried during recording. Deleted it. "
                    f"Jordan texted: 'Send me the raw file. Don't publish. Just send it.' "
                    f"He edited it. Added music. Posted it on MY channel. Title: 'Why I Almost Quit.'"
                ),
                "characters": ["alex", "jordan"],
                "location": "desk_setup",
                "emotion": "broken",
                "visual_notes": "Dark room, single monitor, tears, phone with Jordan's message, deleted file",
                "audio_cues": ["ambient_silence", "phone_vibrate", "sniffle", "delete_key"],
            },
            {
                "id": "the_pivot",
                "title": "The Pivot That Saved Me",
                "content": (
                    f"Jordan's edit of my breakdown: 47,000 views in 48 hours. 2,300 subscribers. "
                    f"Comments: 'Thank you for saying this.' 'I needed this.' 'Subscribed.' "
                    f"Realization: People don't want perfect. They want REAL. "
                    f"Next video: '{self.topic} - The Build That Got Me Through Depression.' 180k views. $847."
                ),
                "characters": ["alex", "jordan"],
                "location": "desk_setup",
                "emotion": "hopeful",
                "visual_notes": "Analytics spike, Jordan editing, comments scrolling, first real revenue",
                "audio_cues": ["notification_success", "level_up", "coin_sound", "relief_sigh"],
            },
            {
                "id": "the_breakthrough",
                "title": "First Real Income",
                "content": (
                    f"Month 6: $3,200. Month 7: $7,800. Month 8: $14,500. "
                    f"Sponsorship: {self.topic} peripheral company, $2,500/video. "
                    f"Memberships: 400 members @ $4.99. Merch: $1,200/month. "
                    f"First month earning MORE than the job. Told my old manager: 'I was right.' "
                    f"He said: 'I'm happy for you.' That meant more."
                ),
                "characters": ["alex", "sam"],
                "location": "desk_setup",
                "emotion": "validated",
                "visual_notes": "Revenue dashboard climbing, sponsor emails, merch designs, old manager text",
                "audio_cues": ["cash_register", "email_swoosh", "cha_ching", "victory_stinger"],
            },
            {
                "id": "current_reality",
                "title": "Where I Am Now",
                "content": (
                    f"18 months later. Full team: editor, thumbnail artist, community manager. "
                    f"Office lease signed. {self.topic} convention panel invitation. "
                    f"Still play {self.topic} every night — not for content. For ME. "
                    f"The job didn't define me. The choice did."
                ),
                "characters": ["alex"],
                "location": "creator_office",
                "emotion": "peaceful",
                "visual_notes": "Team working, convention badge, gaming setup separate from work setup, sunset",
                "audio_cues": ["ambient_office", "game_sounds", "soft_piano"],
            },
            {
                "id": "advice",
                "title": "Advice for You",
                "content": (
                    "Don't quit tomorrow. Build alongside. Prove the demand first. "
                    "But when the math works — when the channel pays rent for 3 months straight — "
                    "don't let fear keep you at a desk building someone else's dream. "
                    "Your {self.topic} knowledge is worth something. Prove it."
                ),
                "characters": ["alex"],
                "location": "desk_setup",
                "emotion": "empowering",
                "visual_notes": "Direct to camera, warm lighting, subscribe animation, next video link",
                "audio_cues": ["outro_music", "subscribe_sound"],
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


__all__ = ["QuitJobTemplate"]