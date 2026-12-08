"""
Script Templates Package
Viral storytelling templates for gaming/creator content
"""

from .base import BaseTemplate, ScriptSegment, Location, Emotion
from .road_to_subs import RoadToSubsTemplate
from .quit_job import QuitJobTemplate
from .how_i_grew import HowIGrewTemplate
from .burnout import BurnoutTemplate
from .gamer_to_creator import GamerToCreatorTemplate
from .viral_video import ViralVideoTemplate
from .day_in_life import DayInLifeTemplate
from .earnings_reveal import EarningsRevealTemplate


# Template registry
TEMPLATES = {
    "road_to_subs": RoadToSubsTemplate,
    "quit_job": QuitJobTemplate,
    "how_i_grew": HowIGrewTemplate,
    "burnout": BurnoutTemplate,
    "gamer_to_creator": GamerToCreatorTemplate,
    "viral_video": ViralVideoTemplate,
    "day_in_life": DayInLifeTemplate,
    "earnings_reveal": EarningsRevealTemplate,
}


def get_template(template_id: str, topic: str = "gaming", **kwargs) -> BaseTemplate:
    """Get a template instance by ID."""
    if template_id not in TEMPLATES:
        raise ValueError(f"Unknown template: {template_id}. Available: {list(TEMPLATES.keys())}")
    return TEMPLATES[template_id](topic=topic, **kwargs)


def list_templates() -> dict:
    """List all available templates with metadata."""
    return {
        tid: {
            "name": cls.NAME,
            "description": cls.DESCRIPTION,
            "default_duration_sec": cls.DEFAULT_DURATION_SEC,
            "shorts_duration_sec": cls.SHORTS_DURATION_SEC,
            "recommended_styles": cls.RECOMMENDED_STYLES,
            "default_characters": cls.DEFAULT_CHARACTERS,
        }
        for tid, cls in TEMPLATES.items()
    }


__all__ = [
    "BaseTemplate",
    "ScriptSegment", 
    "Location",
    "Emotion",
    "TEMPLATES",
    "get_template",
    "list_templates",
    "RoadToSubsTemplate",
    "QuitJobTemplate",
    "HowIGrewTemplate",
    "BurnoutTemplate",
    "GamerToCreatorTemplate",
    "ViralVideoTemplate",
    "DayInLifeTemplate",
    "EarningsRevealTemplate",
]