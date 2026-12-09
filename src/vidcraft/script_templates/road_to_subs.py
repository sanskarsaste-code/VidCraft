"""
Road to X Subscribers Template
"Day 1: 0 subs. Day 100: 100k." - Documentary style journey
"""

from typing import List, Dict, Optional
from .base import BaseTemplate, ScriptSegment


class RoadToSubsTemplate(BaseTemplate):
    TEMPLATE_ID = "road_to_subs"
    NAME = "Road to X Subscribers"
    DESCRIPTION = "Documentary-style journey from 0 to milestone subscribers. Proven viral format."
    DEFAULT_DURATION_SEC = 600  # 10 min
    SHORTS_DURATION_SEC = 180   # 3 min
    RECOMMENDED_STYLES = ["stickman_minimal", "synctoon_default", "anime_cinematic"]
    DEFAULT_CHARACTERS = ["alex", "jordan", "casey"]
    
    BEAT_STRUCTURE = [
        {"id": "hook", "name": "Hook", "duration_pct": 0.04, "required": True},
        {"id": "premise", "name": "The Premise", "duration_pct": 0.06, "required": True},
        {"id": "day_1", "name": "Day 1 - The Start", "duration_pct": 0.10, "required": True},
        {"id": "early_struggle", "name": "Early Struggles (Days 1-30)", "duration_pct": 0.18, "required": True},
        {"id": "first_breakthrough", "name": "First Breakthrough", "duration_pct": 0.12, "required": True},
        {"id": "doubling_down", "name": "Doubling Down on Format", "duration_pct": 0.15, "required": True},
        {"id": "burnout_moment", "name": "The Burnout Moment", "duration_pct": 0.10, "required": True},
        {"id": "mentor_advice", "name": "Mentor Perspective", "duration_pct": 0.08, "required": False},
        {"id": "the_grind", "name": "The Daily Grind Montage", "duration_pct": 0.10, "required": True},
        {"id": "milestone", "name": "Hitting the Milestone", "duration_pct": 0.05, "required": True},
        {"id": "lessons", "name": "Key Lessons Learned", "duration_pct": 0.07, "required": True},
        {"id": "cta", "name": "CTA + Next Journey", "duration_pct": 0.03, "required": True},
    ]
    
    def generate_hook(self) -> str:
        return (
            f"Day 1: Zero subscribers. Zero views. Just me and {self.topic}. "
            f"Day 100: 100,000 subscribers. This is exactly what happened in between."
        )
    
    def generate_title(self) -> str:
        return f"How I Went From 0 to 100K Subs Playing {self.topic}"
    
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
                "emotion": "determined",
                "visual_notes": "Split screen: Day 1 (messy room, 0 subs) vs Day 100 (clean setup, 100k plaque)",
                "audio_cues": ["dramatic_hit", "heartbeat"],
            },
            {
                "id": "premise",
                "title": "The Premise",
                "content": (
                    f"I'd been gaming {self.topic} for 3,000 hours. Knew every mechanic, every strat, every secret. "
                    f"But knowing a game and building a channel around it? Completely different skills. "
                    f"I gave myself 6 months. $2,000 savings. If I didn't hit 10k subs, I'd go back to my job."
                ),
                "characters": ["alex"],
                "location": "desk_setup",
                "emotion": "vulnerable",
                "visual_notes": "Calendar countdown, bank account dwindling, game footage in background",
                "audio_cues": ["ambient_room_tone", "keyboard_typing"],
            },
            {
                "id": "day_1",
                "title": "Day 1 - The Start",
                "content": (
                    f"First video: '{self.topic} Beginner Mistakes I Made.' 47 views. 3 subscribers. "
                    f"One comment: 'Audio sounds like a potato.' Brutal but fair. "
                    f"I posted anyway. Day 2: 'Best {self.topic} Settings for FPS.' 112 views. "
                    f"Day 3: 'I Tried {self.topic} Hardcore Mode.' 203 views. The algorithm didn't care. Neither did I."
                ),
                "characters": ["alex"],
                "location": "desk_setup",
                "emotion": "gritty",
                "visual_notes": "Analytics dashboard close-ups, notification sounds, late night timestamps",
                "audio_cues": ["notification_pop", "mouse_click", "sigh"],
            },
            {
                "id": "early_struggle",
                "title": "Early Struggles (Days 1-30)",
                "content": (
                    f"Thirty days. Thirty videos. Average 150 views. $0.00 revenue. "
                    f"My mom texted: 'How's the YouTube thing?' I said 'Great.' It wasn't. "
                    f"I studied every {self.topic} channel over 100k. Three patterns emerged: "
                    f"One - they all had a recognizable format. Two - they told stories, not just gameplay. "
                    f"Three - they showed their face. I did none of these."
                ),
                "characters": ["alex", "casey"],
                "location": "desk_setup",
                "emotion": "frustrated",
                "visual_notes": "Notebook with analyzed channels, Casey's channel at 500k shown as contrast",
                "audio_cues": ["page_turn", "pen_scratch", "notification_error"],
            },
            {
                "id": "first_breakthrough",
                "title": "First Breakthrough",
                "content": (
                    f"Day 34. I posted '{self.topic} But I Only Use [Worst Weapon].' "
                    f"Not a tutorial. Not a guide. A story. A challenge. Me failing, learning, barely winning. "
                    f"12,000 views in 24 hours. 800 subscribers. One video. "
                    f"The comment section: 'Finally someone playing for FUN not meta.' That was the signal."
                ),
                "characters": ["alex"],
                "location": "desk_setup",
                "emotion": "shocked_joy",
                "visual_notes": "Analytics spike animation, comments scrolling, Alex reading aloud",
                "audio_cues": ["level_up", "notification_success", "coin_sound"],
            },
            {
                "id": "doubling_down",
                "title": "Doubling Down on Format",
                "content": (
                    f"I built a series: '{self.topic} Challenge Run: Episode 1-50.' "
                    f"Same intro. Same music. Same energy. Every episode: one rule, one goal, one story. "
                    f"Episode 7: 'No Healing Items.' Episode 12: 'Pacifist Run.' Episode 19: 'Speedrun Strats.' "
                    f"Subscribers compounded: 2k, 5k, 12k, 28k. The format WAS the brand."
                ),
                "characters": ["alex", "sam"],
                "location": "desk_setup",
                "emotion": "focused",
                "visual_notes": "Content calendar, episode thumbnails grid, subscriber graph climbing",
                "audio_cues": ["fast_forward", "whoosh_transition", "music_stinger_chapter"],
            },
            {
                "id": "burnout_moment",
                "title": "The Burnout Moment",
                "content": (
                    f"Day 73. I'd posted daily for 73 days. 4 hours sleep. Editing till 4 AM. "
                    f"Episode 37 rendered wrong. Audio desynced. I sat on the floor and cried. "
                    f"Not because of the video. Because I'd tied my worth to a number. "
                    f"Jordan (my mentor) called: 'You're building a career, not a sprint. Take Thursday off.'"
                ),
                "characters": ["alex", "jordan"],
                "location": "desk_setup",
                "emotion": "broken",
                "visual_notes": "Dark room, only monitor light, phone screen with Jordan's text, tear",
                "audio_cues": ["heartbeat", "phone_vibrate", "ambient_silence"],
            },
            {
                "id": "mentor_advice",
                "title": "Mentor Perspective",
                "content": (
                    f"Jordan: 'Everyone hits the wall. The ones who quit? They made it about the numbers. "
                    f"The ones who stay? They make it about the craft. Your {self.topic} knowledge is rare. "
                    f'Your perspective is unique. Don\'t lose that chasing "viral." '
                    f"Next video: teach me one thing I didn't know about {self.topic}. Just one.'"
                ),
                "characters": ["jordan"],
                "location": "mentor_studio",
                "emotion": "wise",
                "visual_notes": "Warm lighting, vintage mic, wall of plaques, Jordan leaning forward",
                "audio_cues": ["room_tone_warm", "mic_adjust"],
            },
            {
                "id": "the_grind",
                "title": "The Daily Grind Montage",
                "content": (
                    f"Days 74-95. Back to basics. One {self.topic} mechanic per video. Deep dive. "
                    f"'Why {self.topic} Enemy AI Cheats (And How to Exploit It).' 89k views. "
                    f"'The {self.topic} Economy Broken Down.' 156k views. "
                    f"'I Found a {self.topic} Secret Dev Room.' 340k views. "
                    f"90k subs. 95k. 99k. The compound interest of consistency."
                ),
                "characters": ["alex"],
                "location": "desk_setup",
                "emotion": "flow_state",
                "visual_notes": "Fast cuts: recording, editing, thumbnail design, publish, repeat. Timelapse energy.",
                "audio_cues": ["montage_music", "fast_keyboard", "whoosh", "publish_sound"],
            },
            {
                "id": "milestone",
                "title": "Hitting 100,000",
                "content": (
                    f"Day 100. 6:47 AM. 99,987 subscribers. I hit refresh. 99,994. 99,999. "
                    f"100,000. The plaque email arrived before I could screenshot. "
                    f"No confetti. No parade. Just quiet. And the thought: 'Okay. What's the next mountain?'"
                ),
                "characters": ["alex"],
                "location": "desk_setup",
                "emotion": "quiet_triumph",
                "visual_notes": "Real-time subscriber counter, plaque email, sunrise through window",
                "audio_cues": ["notification_success", "ambient_morning", "soft_piano"],
            },
            {
                "id": "lessons",
                "title": "Key Lessons Learned",
                "content": (
                    "One: Format beats talent. A mediocre video in a proven format outperforms a masterpiece with no structure. "
                    "Two: Story > Gameplay. People subscribe to YOU playing the game, not the game itself. "
                    "Three: Rest is part of the work. The week I took off? Next video hit 200k. "
                    "Four: Find your Jordan. You need someone who's been there. "
                    "Five: The game doesn't matter. Your perspective on it does."
                ),
                "characters": ["alex"],
                "location": "desk_setup",
                "emotion": "reflective",
                "visual_notes": "Five lessons as animated cards, each with b-roll example from journey",
                "audio_cues": ["whoosh_card", "soft_chime_per_lesson"],
            },
            {
                "id": "cta",
                "title": "What's Next",
                "content": (
                    f"100k was the milestone. 1M is the mission. Next series: 'Road to 1M: {self.topic} Edition.' "
                    f"New format. New challenges. Same grind. "
                    f"If you're on Day 1 right now — keep posting. The algorithm owes you nothing. "
                    f"But consistency? Consistency pays compound interest. Subscribe. Let's climb together."
                ),
                "characters": ["alex"],
                "location": "desk_setup",
                "emotion": "inviting",
                "visual_notes": "End screen: Subscribe button, next video preview, social handles",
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


__all__ = ["RoadToSubsTemplate"]