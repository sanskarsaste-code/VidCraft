"""
Viral Video Template
"The video that changed everything" - Short-form friendly
"""

from typing import List, Dict, Optional
from .base import BaseTemplate, ScriptSegment


class ViralVideoTemplate(BaseTemplate):
    TEMPLATE_ID = "viral_video"
    NAME = "The Video That Changed Everything"
    DESCRIPTION = "Short-form optimized. High hook, fast pace, shareable. 2-5 min long-form, 60-90s shorts."
    DEFAULT_DURATION_SEC = 300  # 5 min
    SHORTS_DURATION_SEC = 90    # 1.5 min
    RECOMMENDED_STYLES = ["stickman_meme", "stickman_minimal", "synctoon_default"]
    DEFAULT_CHARACTERS = ["alex", "casey"]
    
    BEAT_STRUCTURE = [
        {"id": "hook", "name": "The Result First", "duration_pct": 0.08, "required": True},
        {"id": "before", "name": "Before That Video", "duration_pct": 0.15, "required": True},
        {"id": "the_video", "name": "The Video Breakdown", "duration_pct": 0.30, "required": True},
        {"id": "after", "name": "The Aftermath (48 Hours)", "duration_pct": 0.20, "required": True},
        {"id": "why", "name": "Why It Worked (Steal This)", "duration_pct": 0.17, "required": True},
        {"id": "cta", "name": "CTA", "duration_pct": 0.10, "required": True},
    ]
    
    def generate_hook(self) -> str:
        return (
            f"1.2 million views. 7,000 subscribers. $0 ad spend. "
            f"One {self.topic} video changed my entire channel. "
            f"Here's the exact video, why it exploded, and the template so you can do it too."
        )
    
    def generate_title(self) -> str:
        return f"The {self.topic} Video That Got 1.2M Views (Breakdown)"
    
    def generate_segments(self) -> List[ScriptSegment]:
        durations = self._allocate_durations()
        segments = []
        
        beat_data = [
            {
                "id": "hook",
                "title": "The Result First",
                "content": self.generate_hook(),
                "characters": ["alex"],
                "location": "desk_setup",
                "emotion": "excited",
                "visual_notes": "Analytics: 1.2M views, 7k subs, $0 spend, 48hr timeline",
                "audio_cues": ["viral_sound", "counter_spin", "cha_ching"],
            },
            {
                "id": "before",
                "title": "Before That Video",
                "content": (
                    f"3 months. 47 videos. 2,300 subs. Average 800 views. "
                    f"I was the 'consistent but small' {self.topic} channel. "
                    f"Tried trends. Tried shorts. Tried collabs. Flat. "
                    f"Then I had an idea: 'What if I [impossible challenge] in {self.topic}?'"
                ),
                "characters": ["alex"],
                "location": "desk_setup",
                "emotion": "frustrated",
                "visual_notes": "Flat analytics graph, failed attempts montage, lightbulb moment",
                "audio_cues": ["flatline", "fail_sounds", "lightbulb_ding"],
            },
            {
                "id": "the_video",
                "title": "The Video Breakdown",
                "content": (
                    f"Title: 'I Beat {self.topic} Hardcore With ONLY [Worst Weapon].' "
                    f"Thumbnail: Me dying 47 times (collage) + 'IMPOSSIBLE?' text. "
                    f"0-15s: Hook — 'Everyone said this weapon is useless. I proved them wrong.' "
                    f"15s-3m: Journey — Each boss attempt, strategy evolution, near-deaths. "
                    f"3m-7m: Climax — Final boss, 1 HP, clutch win. "
                    f"7m-8m: Lesson — 'Meta doesn't matter. Mastery does.' "
                    f"8m: CTA — 'Sub for [next impossible challenge].'"
                ),
                "characters": ["alex"],
                "location": "desk_setup",
                "emotion": "analytical",
                "visual_notes": "Video timeline with retention markers, thumbnail A/B, key moments highlighted",
                "audio_cues": ["video_play", "retention_spike", "climax_music", "lesson_chime"],
            },
            {
                "id": "after",
                "title": "The Aftermath (48 Hours)",
                "content": (
                    "Hour 1: 10k views. Normal. Hour 6: 100k. 'Okay...' Hour 12: 400k. Phone dying from notifications. "
                    "Hour 24: 800k. {self.topic} subreddit #1 post. Discord 500 new members. "
                    "Hour 36: 1.1M. Sponsor email: 'We saw your video.' "
                    "Hour 48: 1.2M. 7k subs. $0 spent. The algorithm finally *pushed*."
                ),
                "characters": ["alex", "casey"],
                "location": "desk_setup",
                "emotion": "disbelief",
                "visual_notes": "Hour-by-hour counter, notification flood, reddit post, sponsor email, sub counter",
                "audio_cues": ["counter_fast", "notification_flood", "reddit_upvote", "email_premium"],
            },
            {
                "id": "why",
                "title": "Why It Worked (Steal This Template)",
                "content": (
                    "Element 1: IMPOSSIBLE goal in title/thumbnail. Curiosity gap. "
                    "Element 2: GENUINE struggle. Not staged. Real fails, real emotion. "
                    "Element 3: PROGRESSION visible. Viewer learns WITH you. "
                    "Element 4: COMMUNITY stakes. 'Chat told me to try X.' Viewer investment. "
                    "Element 5: SATISFYING payoff. Not just win — MASTERY demonstrated. "
                    "Template: [Impossible Goal] → [Why Impossible] → [Real Attempts] → [Community Input] → [Mastery Win] → [Lesson]"
                ),
                "characters": ["alex", "sam"],
                "location": "desk_setup",
                "emotion": "teaching",
                "visual_notes": "5 element cards, template card fill-in-blanks, steal this graphic",
                "audio_cues": ["card_flip", "template_write", "steal_stamp"],
            },
            {
                "id": "cta",
                "title": "CTA",
                "content": (
                    f"Your {self.topic} impossible challenge? Comment it. I'll pick one and WE'LL do it next. "
                    "Download the thumbnail template (link). Next: 'I Tried YOUR Impossible {self.topic} Challenges.'"
                ),
                "characters": ["alex"],
                "location": "desk_setup",
                "emotion": "engaging",
                "visual_notes": "Comment challenge, template download, next video teaser",
                "audio_cues": ["challenge_accept", "download", "next_video"],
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


__all__ = ["ViralVideoTemplate"]