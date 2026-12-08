"""
Base Script Template Class
All viral story templates inherit from this.
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Any
from datetime import datetime
import json


@dataclass
class ScriptSegment:
    """A single segment/beat in the script."""
    id: str
    title: str
    content: str
    duration_sec: float
    characters: List[str]  # Character IDs present
    location: str
    emotion: str
    visual_notes: str
    audio_cues: List[str] = field(default_factory=list)  # SFX, music changes
    camera_notes: str = ""
    
    def to_dict(self) -> Dict:
        return {
            "id": self.id,
            "title": self.title,
            "content": self.content,
            "duration_sec": self.duration_sec,
            "characters": self.characters,
            "location": self.location,
            "emotion": self.emotion,
            "visual_notes": self.visual_notes,
            "audio_cues": self.audio_cues,
            "camera_notes": self.camera_notes,
        }


@dataclass
class Script:
    """Complete script with metadata."""
    template_id: str
    topic: str
    title: str
    hook: str
    target_duration_sec: float
    format_type: str  # "long_form" or "shorts"
    segments: List[ScriptSegment]
    characters_used: List[str]
    style_recommendation: str
    tts_voice: str
    caption_style: str
    created_at: str = field(default_factory=lambda: datetime.now().isoformat())
    metadata: Dict = field(default_factory=dict)
    
    def total_estimated_duration(self) -> float:
        return sum(s.duration_sec for s in self.segments)
    
    def to_json(self) -> str:
        return json.dumps({
            "template_id": self.template_id,
            "topic": self.topic,
            "title": self.title,
            "hook": self.hook,
            "target_duration_sec": self.target_duration_sec,
            "format_type": self.format_type,
            "segments": [s.to_dict() for s in self.segments],
            "characters_used": self.characters_used,
            "style_recommendation": self.style_recommendation,
            "tts_voice": self.tts_voice,
            "caption_style": self.caption_style,
            "created_at": self.created_at,
            "metadata": self.metadata,
        }, indent=2)
    
    @classmethod
    def from_json(cls, json_str: str) -> "Script":
        data = json.loads(json_str)
        segments = [ScriptSegment(**s) for s in data["segments"]]
        data["segments"] = segments
        return cls(**data)


class BaseTemplate(ABC):
    """Abstract base for all script templates."""
    
    # Override in subclasses
    TEMPLATE_ID: str = "base"
    NAME: str = "Base Template"
    DESCRIPTION: str = ""
    DEFAULT_DURATION_SEC: float = 600  # 10 min
    SHORTS_DURATION_SEC: float = 120   # 2 min
    RECOMMENDED_STYLES: List[str] = ["stickman_minimal", "synctoon_default"]
    DEFAULT_CHARACTERS: List[str] = ["alex"]
    
    # Viral structure beats (override with specific beats)
    BEAT_STRUCTURE: List[Dict] = [
        {"id": "hook", "name": "Hook", "duration_pct": 0.05, "required": True},
        {"id": "context", "name": "Context", "duration_pct": 0.10, "required": True},
        {"id": "journey_1", "name": "Journey Act 1", "duration_pct": 0.30, "required": True},
        {"id": "turning_point", "name": "Turning Point", "duration_pct": 0.15, "required": True},
        {"id": "journey_2", "name": "Journey Act 2", "duration_pct": 0.25, "required": True},
        {"id": "climax", "name": "Climax", "duration_pct": 0.10, "required": True},
        {"id": "resolution", "name": "Resolution", "duration_pct": 0.05, "required": True},
    ]
    
    def __init__(self, topic: str, duration_sec: Optional[float] = None, 
                 format_type: str = "long_form", custom_beats: Optional[List[Dict]] = None):
        self.topic = topic
        self.duration_sec = duration_sec or (self.SHORTS_DURATION_SEC if format_type == "shorts" else self.DEFAULT_DURATION_SEC)
        self.format_type = format_type
        self.custom_beats = custom_beats or self.BEAT_STRUCTURE
    
    @abstractmethod
    def generate_segments(self) -> List[ScriptSegment]:
        """Generate script segments for this topic."""
        pass
    
    @abstractmethod
    def generate_hook(self) -> str:
        """Generate the opening hook."""
        pass
    
    @abstractmethod
    def generate_title(self) -> str:
        """Generate video title."""
        pass
    
    def get_characters(self) -> List[str]:
        """Characters used in this template."""
        return self.DEFAULT_CHARACTERS
    
    def get_style_recommendation(self) -> str:
        """Recommended animation style."""
        return self.RECOMMENDED_STYLES[0]
    
    def get_tts_voice(self) -> str:
        """Default TTS voice."""
        return "piper_male"
    
    def get_caption_style(self) -> str:
        """Default caption style."""
        return "viral_yellow"
    
    def build_script(self) -> Script:
        """Build complete script object."""
        segments = self.generate_segments()
        return Script(
            template_id=self.TEMPLATE_ID,
            topic=self.topic,
            title=self.generate_title(),
            hook=self.generate_hook(),
            target_duration_sec=self.duration_sec,
            format_type=self.format_type,
            segments=segments,
            characters_used=self.get_characters(),
            style_recommendation=self.get_style_recommendation(),
            tts_voice=self.get_tts_voice(),
            caption_style=self.get_caption_style(),
        )
    
    def _allocate_durations(self) -> List[float]:
        """Allocate duration across beats based on percentages."""
        total_pct = sum(b.get("duration_pct", 0) for b in self.custom_beats if b.get("required", True))
        durations = []
        for beat in self.custom_beats:
            if beat.get("required", True):
                pct = beat.get("duration_pct", 0) / total_pct if total_pct > 0 else 0
                durations.append(self.duration_sec * pct)
            else:
                durations.append(0)
        return durations


def create_template(template_id: str, topic: str, duration_sec: Optional[float] = None,
                    format_type: str = "long_form") -> BaseTemplate:
    """Factory function to create template by ID."""
    from . import road_to_subs, quit_job, how_i_grew, burnout, gamer_to_creator
    from . import viral_video, day_in_life, earnings_reveal
    
    templates = {
        "road_to_subs": road_to_subs.RoadToSubsTemplate,
        "quit_job": quit_job.QuitJobTemplate,
        "how_i_grew": how_i_grew.HowIGrewTemplate,
        "burnout": burnout.BurnoutTemplate,
        "gamer_to_creator": gamer_to_creator.GamerToCreatorTemplate,
        "viral_video": viral_video.ViralVideoTemplate,
        "day_in_life": day_in_life.DayInLifeTemplate,
        "earnings_reveal": earnings_reveal.EarningsRevealTemplate,
    }
    
    if template_id not in templates:
        raise ValueError(f"Unknown template: {template_id}. Available: {list(templates.keys())}")
    
    return templates[template_id](topic, duration_sec, format_type)


__all__ = [
    "ScriptSegment", "Script", "BaseTemplate", "create_template",
]