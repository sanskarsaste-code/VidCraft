"""
How I Grew Template
"The exact 3 formats that worked" - Educational + story hybrid
"""

from typing import List, Dict, Optional
from .base import BaseTemplate, ScriptSegment


class HowIGrewTemplate(BaseTemplate):
    TEMPLATE_ID = "how_i_grew"
    NAME = "How I Grew from 0 to 100k"
    DESCRIPTION = "Educational breakdown of exact strategies. High retention, shareable, establishes authority."
    DEFAULT_DURATION_SEC = 720  # 12 min
    SHORTS_DURATION_SEC = 180   # 3 min
    RECOMMENDED_STYLES = ["stickman_minimal", "synctoon_default", "manim_edu"]
    DEFAULT_CHARACTERS = ["alex", "sam"]
    
    BEAT_STRUCTURE = [
        {"id": "hook", "name": "Hook + Promise", "duration_pct": 0.04, "required": True},
        {"id": "baseline", "name": "The Starting Baseline", "duration_pct": 0.06, "required": True},
        {"id": "format_1", "name": "Format 1: The Series", "duration_pct": 0.18, "required": True},
        {"id": "format_2", "name": "Format 2: The Deep Dive", "duration_pct": 0.18, "required": True},
        {"id": "format_3", "name": "Format 3: The Story", "duration_pct": 0.18, "required": True},
        {"id": "systems", "name": "The Systems Behind It", "duration_pct": 0.15, "required": True},
        {"id": "mistakes", "name": "3 Mistakes That Cost Months", "duration_pct": 0.10, "required": True},
        {"id": "template", "name": "Steal My Template", "duration_pct": 0.06, "required": True},
        {"id": "cta", "name": "CTA + Resources", "duration_pct": 0.05, "required": True},
    ]
    
    def generate_hook(self) -> str:
        return (
            f"0 to 100k subscribers in 8 months playing {self.topic}. "
            f"Not luck. Not algorithm hacking. Three repeatable formats. "
            f"Today I'm giving you the exact templates, the analytics, and the mistakes — so you don't repeat them."
        )
    
    def generate_title(self) -> str:
        return f"How I Grew 0-100K Subs with {self.topic} (Exact 3 Formats)"
    
    def generate_segments(self) -> List[ScriptSegment]:
        durations = self._allocate_durations()
        segments = []
        
        beat_data = [
            {
                "id": "hook",
                "title": "Hook + Promise",
                "content": self.generate_hook(),
                "characters": ["alex"],
                "location": "desk_setup",
                "emotion": "confident",
                "visual_notes": "Subscriber graph 0→100k, three format icons appear",
                "audio_cues": ["whoosh_graph", "stinger_promise"],
            },
            {
                "id": "baseline",
                "title": "The Starting Baseline",
                "content": (
                    f"Day 1: 0 subs, 0 views, 0 clue. My {self.topic} knowledge: 4,000 hours. "
                    f"My video skills: Windows Movie Maker level. "
                    f"First 10 videos averaged 87 views. I almost quit. "
                    f"Then I studied 50 {self.topic} channels over 50k subs. Three patterns. Zero exceptions."
                ),
                "characters": ["alex"],
                "location": "desk_setup",
                "emotion": "analytical",
                "visual_notes": "Notebook with 50 channels analyzed, three patterns highlighted",
                "audio_cues": ["page_flip", "pen_tap", "highlight_sound"],
            },
            {
                "id": "format_1",
                "title": "Format 1: The Series (Compound Interest)",
                "content": (
                    f"'{self.topic} Challenge Run: Episode 1-∞.' Same intro, same music, same energy. "
                    f"Each episode: ONE rule change. 'No healing.' 'Pacifist.' 'Speedrun strats.' "
                    f"Why it works: Subscribers know what to expect. Algorithm learns the pattern. "
                    f"Retention: 65% avg. Subs per video: 400+. "
                    f"Template: [Hook: Rule] → [Attempt 1 Fail] → [Strategy] → [Success] → [Next Episode Tease]"
                ),
                "characters": ["alex", "sam"],
                "location": "desk_setup",
                "emotion": "teaching",
                "visual_notes": "Episode thumbnail grid, retention graph, template card on screen",
                "audio_cues": ["chalkboard_write", "graph_draw", "template_pop"],
            },
            {
                "id": "format_2",
                "title": "Format 2: The Deep Dive (Search Traffic)",
                "content": (
                    f"'{self.topic} [Mechanic] Explained: Why It Works & How to Exploit It.' "
                    f"Evergreen search volume. People SEARCH this. Not browse. SEARCH. "
                    f"Examples: 'Enemy AI Pathfinding,' 'Economy Inflation Fix,' 'Hidden Stat Mechanics.' "
                    f"Retention: 55% (lower, but longer watch time). Subs per video: 150+. "
                    f"Compound: 6 months later, still getting 200 views/day from search."
                ),
                "characters": ["alex", "sam"],
                "location": "desk_setup",
                "emotion": "teaching",
                "visual_notes": "Search volume graphs, evergreen vs browse comparison, analytics long-tail",
                "audio_cues": ["search_type", "graph_animate", "cash_register_subtle"],
            },
            {
                "id": "format_3",
                "title": "Format 3: The Story (Browse + Share)",
                "content": (
                    f"'I Beat {self.topic} Hardcore With Only [Worst Item].' "
                    f"Narrative arc. Stakes. Failure. Redemption. Shareable. "
                    f"Retention: 72% (highest). Shares: 400+. Subs per video: 800+. "
                    f"Structure: [Impossible Goal] → [Why It's Impossible] → [Journey] → [Climax] → [Lesson]. "
                    f"This format builds FANS, not just viewers."
                ),
                "characters": ["alex", "sam"],
                "location": "desk_setup",
                "emotion": "inspiring",
                "visual_notes": "Story arc diagram, share metrics, fan comments, climax moment replay",
                "audio_cues": ["story_arc_draw", "share_icon", "heart_beat"],
            },
            {
                "id": "systems",
                "title": "The Systems Behind It",
                "content": (
                    "System 1: Idea → Thumbnail FIRST. If thumbnail doesn't work, idea dies. "
                    "System 2: Batch record Sundays. 4 videos in 6 hours. Edit Mon-Thu. "
                    "System 3: Community posts = retention fuel. Polls, behind-scenes, questions. "
                    "System 4: Reply to EVERY comment first 2 hours. Algorithm watches. "
                    "System 5: Monthly 'what worked' review. Double down. Kill the rest."
                ),
                "characters": ["alex", "sam"],
                "location": "desk_setup",
                "emotion": "systematic",
                "visual_notes": "System cards with icons, calendar view, community tab examples",
                "audio_cues": ["system_card_flip", "calendar_sound", "notification_pop"],
            },
            {
                "id": "mistakes",
                "title": "3 Mistakes That Cost Months",
                "content": (
                    "Mistake 1: Perfect > Consistent. Spent 2 weeks on one video. 2k views. "
                    "Same week: 3 'good enough' videos. 15k views combined. "
                    "Mistake 2: Ignoring Shorts. Started Month 6. Instant 40% sub boost. "
                    "Mistake 3: No email list. YouTube owns the audience. Newsletter = insurance."
                ),
                "characters": ["alex"],
                "location": "desk_setup",
                "emotion": "vulnerable",
                "visual_notes": "Mistake cards with 'X' stamp, corrected version green check",
                "audio_cues": ["error_buzz", "correction_chime", "lessed_learned"],
            },
            {
                "id": "template",
                "title": "Steal My Template",
                "content": (
                    "Video Structure Template (copy this):\n"
                    "0-15s: Hook — 'I [did impossible thing] in [game]'\n"
                    "15-45s: Context — Why this matters, stakes, my credibility\n"
                    "45s-60%: Journey — Attempts, fails, strategy evolution\n"
                    "60-85%: Climax — The moment it works\n"
                    "85-95%: Lesson — What YOU can apply\n"
                    "95-100%: CTA — 'Sub for [next impossible thing]'\n"
                    "Description: Timestamps, links, newsletter, gear."
                ),
                "characters": ["alex"],
                "location": "desk_setup",
                "emotion": "generous",
                "visual_notes": "Template card fills screen, downloadable link in description",
                "audio_cues": ["template_write", "download_sound"],
            },
            {
                "id": "cta",
                "title": "CTA + Resources",
                "content": (
                    f"These three formats work for ANY niche. Not just {self.topic}. "
                    f"Gaming, coding, cooking, finance — same psychology. "
                    f"Comment your niche. I'll tell you which format fits. "
                    f"Download my Notion template (link below). Next video: 'How I Script Every Video in 20 Min.'"
                ),
                "characters": ["alex"],
                "location": "desk_setup",
                "emotion": "inviting",
                "visual_notes": "Notion template preview, comment prompt, next video thumbnail",
                "audio_cues": ["outro_music", "comment_sound", "next_video_whoosh"],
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


__all__ = ["HowIGrewTemplate"]