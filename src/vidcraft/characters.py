"""
Character System
Consistent character identity across all videos - the 'face' of the channel
"""

from dataclasses import dataclass, field
from typing import Dict, List, Optional, Any
from enum import Enum
import json
from pathlib import Path


class CharacterArchetype(Enum):
    """Character archetypes for creator channels."""
    THE_GRINDER = "the_grinder"           # Relatable, hardworking, consistent
    THE_EXPERT = "the_expert"             # Knowledgeable, analytical, teaches
    THE_UNDERDOG = "the_underdog"         # Started from nothing, overcame odds
    THE_STORYTELLER = "the_storyteller"   # Narrative-focused, emotional, engaging
    THE_EXPERIMENTER = "the_experimenter" # Tries crazy things, entertaining
    THE_MENTOR = "the_mentor"             # Helps others, shares wisdom
    THE_CHAOTIC = "the_chaotic"           # Funny, unpredictable, meme-worthy


class CharacterRole(Enum):
    """Role in the narrative."""
    PROTAGONIST = "protagonist"           # Main character (the creator)
    SIDEKICK = "sidekick"                 # Friend/editor/commentary
    MENTOR = "mentor"                     # Wise guide
    RIVAL = "rival"                       # Friendly competition
    COMMUNITY = "community"               # Represents audience/chat
    ANTAGONIST = "antagonist"             # Algorithm, burnout, imposter syndrome


@dataclass
class VisualTraits:
    """Visual characteristics for consistent rendering."""
    # Core identity (must stay consistent)
    hair_color: str = "brown"
    hair_style: str = "messy_short"
    eye_color: str = "blue"
    skin_tone: str = "light"
    
    # Clothing (signature look)
    signature_outfit: str = "hoodie_headphones"  # hoodie_headphones, gaming_jersey, casual_tee, studio_shirt
    color_palette: List[str] = field(default_factory=lambda: ["#2D3436", "#636E72", "#74B9FF", "#FDCB6E"])
    
    # Accessories (recognition anchors)
    glasses: bool = False
    headphones: str = "over_ear_black"  # none, over_ear_black, earbuds, gaming_headset
    jewelry: List[str] = field(default_factory=list)
    
    # Animation style modifiers
    line_weight: float = 1.0
    shading_style: str = "cel"  # cel, soft, flat, ghibli
    expressiveness: float = 1.0  # 0.5 = subtle, 1.0 = normal, 1.5 = anime
    
    # Consistency anchors (NEVER change)
    birthmark: Optional[str] = None  # e.g., "left_cheek_small"
    signature_pose: str = "arms_crossed_thinking"
    idle_animation: str = "breathe_subtle"


@dataclass
class VoiceProfile:
    """Voice characteristics for TTS consistency."""
    # Primary TTS voice (must match across all videos)
    tts_engine: str = "xtts_v2"  # xtts_v2, bark, coqui, edge, elevenlabs
    voice_id: str = "male_narrator_deep"  # Reference to cloned/selected voice
    reference_audio: Optional[str] = None  # Path to reference clip for cloning
    
    # Prosody settings
    speaking_rate: float = 1.0      # 0.5-2.0
    pitch: float = 0.0              # -1.0 to 1.0 (semitones)
    energy: float = 1.0             # 0.5-1.5
    emotion_default: str = "neutral"
    
    # Style presets for different emotions
    emotion_presets: Dict[str, Dict[str, float]] = field(default_factory=lambda: {
        "excited": {"rate": 1.15, "pitch": 0.1, "energy": 1.2},
        "sad": {"rate": 0.85, "pitch": -0.1, "energy": 0.7},
        "angry": {"rate": 1.1, "pitch": 0.05, "energy": 1.3},
        "teaching": {"rate": 0.95, "pitch": 0.0, "energy": 0.9},
        "storytelling": {"rate": 0.9, "pitch": -0.05, "energy": 0.85},
        "vulnerable": {"rate": 0.8, "pitch": -0.15, "energy": 0.6},
        "confident": {"rate": 1.0, "pitch": 0.05, "energy": 1.1},
    })


@dataclass
class Personality:
    """Personality traits that drive dialogue and decisions."""
    # Big Five (0-1)
    openness: float = 0.7
    conscientiousness: float = 0.8
    extraversion: float = 0.5
    agreeableness: float = 0.7
    neuroticism: float = 0.4
    
    # Creator-specific
    work_ethic: str = "obsessive"  # balanced, intense, obsessive
    humor_style: str = "dry"       # dry, self_deprecating, energetic, sarcastic, wholesome
    vulnerability_level: float = 0.6  # How much they share struggles
    authority_tone: str = "peer"   # peer, expert, humble_expert
    
    # Catchphrases / verbal tics (consistency anchors)
    catchphrases: List[str] = field(default_factory=lambda: [
        "Here's the thing...",
        "Real talk:",
        "Nobody talks about this but...",
        "Let me show you...",
    ])
    filler_words: List[str] = field(default_factory=lambda: ["so", "actually", "basically"])
    laugh_style: str = "short_nasal"  # short_nasal, wheeze, silent, belly


@dataclass
class Backstory:
    """Character history that informs current narrative."""
    # Origin
    started_creating: str = "2022-01-15"
    reason_started: str = "laid_off_pandemic"
    first_game: str = "Minecraft"
    first_setup: str = "ps4_headset_30_dollar"
    
    # Milestones
    first_100_subs: str = "2022-04-20"
    first_1000_subs: str = "2022-08-15"
    first_dollar: str = "2022-10-03"
    quit_job_date: str = "2023-06-01"
    first_100k_subs: str = "2024-02-14"
    
    # Struggles (for vulnerability arcs)
    burnout_date: str = "2023-11-15"
    biggest_failure: str = "course_launch_flopped"
    turning_point: str = "hired_editor"
    
    # Relationships
    partner_name: str = "Jordan"
    editor_name: str = "Sam"
    best_creator_friend: str = "Casey"
    mentor: Optional[str] = None


@dataclass
class Character:
    """Complete character definition - the channel's consistent identity."""
    # Identity
    id: str
    name: str
    display_name: str
    archetype: CharacterArchetype
    role: CharacterRole
    
    # Visual & Voice
    visual: VisualTraits = field(default_factory=VisualTraits)
    voice: VoiceProfile = field(default_factory=VoiceProfile)
    
    # Personality & Backstory
    personality: Personality = field(default_factory=Personality)
    backstory: Backstory = field(default_factory=Backstory)
    
    # Metadata
    is_protagonist: bool = False
    created_at: str = ""
    version: int = 1
    
    # Animation references (per style)
    animation_refs: Dict[str, Dict[str, Any]] = field(default_factory=dict)
    
    def to_dict(self) -> dict:
        """Serialize to dictionary."""
        return {
            "id": self.id,
            "name": self.name,
            "display_name": self.display_name,
            "archetype": self.archetype.value,
            "role": self.role.value,
            "visual": self._visual_to_dict(),
            "voice": self._voice_to_dict(),
            "personality": self._personality_to_dict(),
            "backstory": self._backstory_to_dict(),
            "is_protagonist": self.is_protagonist,
            "created_at": self.created_at,
            "version": self.version,
            "animation_refs": self.animation_refs,
        }
    
    def _visual_to_dict(self) -> dict:
        v = self.visual
        return {
            "hair_color": v.hair_color,
            "hair_style": v.hair_style,
            "eye_color": v.eye_color,
            "skin_tone": v.skin_tone,
            "signature_outfit": v.signature_outfit,
            "color_palette": v.color_palette,
            "glasses": v.glasses,
            "headphones": v.headphones,
            "jewelry": v.jewelry,
            "line_weight": v.line_weight,
            "shading_style": v.shading_style,
            "expressiveness": v.expressiveness,
            "birthmark": v.birthmark,
            "signature_pose": v.signature_pose,
            "idle_animation": v.idle_animation,
        }
    
    def _voice_to_dict(self) -> dict:
        v = self.voice
        return {
            "tts_engine": v.tts_engine,
            "voice_id": v.voice_id,
            "reference_audio": v.reference_audio,
            "speaking_rate": v.speaking_rate,
            "pitch": v.pitch,
            "energy": v.energy,
            "emotion_default": v.emotion_default,
            "emotion_presets": v.emotion_presets,
        }
    
    def _personality_to_dict(self) -> dict:
        p = self.personality
        return {
            "openness": p.openness,
            "conscientiousness": p.conscientiousness,
            "extraversion": p.extraversion,
            "agreeableness": p.agreeableness,
            "neuroticism": p.neuroticism,
            "work_ethic": p.work_ethic,
            "humor_style": p.humor_style,
            "vulnerability_level": p.vulnerability_level,
            "authority_tone": p.authority_tone,
            "catchphrases": p.catchphrases,
            "filler_words": p.filler_words,
            "laugh_style": p.laugh_style,
        }
    
    def _backstory_to_dict(self) -> dict:
        b = self.backstory
        return {
            "started_creating": b.started_creating,
            "reason_started": b.reason_started,
            "first_game": b.first_game,
            "first_setup": b.first_setup,
            "first_100_subs": b.first_100_subs,
            "first_1000_subs": b.first_1000_subs,
            "first_dollar": b.first_dollar,
            "quit_job_date": b.quit_job_date,
            "first_100k_subs": b.first_100k_subs,
            "burnout_date": b.burnout_date,
            "biggest_failure": b.biggest_failure,
            "turning_point": b.turning_point,
            "partner_name": b.partner_name,
            "editor_name": b.editor_name,
            "best_creator_friend": b.best_creator_friend,
            "mentor": b.mentor,
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> "Character":
        """Deserialize from dictionary."""
        char = cls(
            id=data["id"],
            name=data["name"],
            display_name=data["display_name"],
            archetype=CharacterArchetype(data["archetype"]),
            role=CharacterRole(data["role"]),
            is_protagonist=data.get("is_protagonist", False),
            created_at=data.get("created_at", ""),
            version=data.get("version", 1),
            animation_refs=data.get("animation_refs", {}),
        )
        
        # Reconstruct nested objects
        if "visual" in data:
            char.visual = VisualTraits(**data["visual"])
        if "voice" in data:
            char.voice = VoiceProfile(**data["voice"])
        if "personality" in data:
            char.personality = Personality(**data["personality"])
        if "backstory" in data:
            char.backstory = Backstory(**data["backstory"])
        
        return char
    
    def save(self, path: Path) -> None:
        """Save character to JSON file."""
        path.parent.mkdir(parents=True, exist_ok=True)
        with open(path, 'w') as f:
            json.dump(self.to_dict(), f, indent=2)
    
    @classmethod
    def load(cls, path: Path) -> "Character":
        """Load character from JSON file."""
        with open(path, 'r') as f:
            data = json.load(f)
        return cls.from_dict(data)


# Default protagonist - "Alex" (the creator persona)
def create_default_protagonist(name: str = "Alex", topic: str = "gaming") -> Character:
    """Create the default channel protagonist."""
    from datetime import datetime
    
    return Character(
        id="protagonist",
        name=name.lower(),
        display_name=name,
        archetype=CharacterArchetype.THE_GRINDER,
        role=CharacterRole.PROTAGONIST,
        is_protagonist=True,
        created_at=datetime.now().isoformat(),
        visual=VisualTraits(
            hair_color="dark_brown",
            hair_style="messy_short",
            eye_color="hazel",
            skin_tone="light",
            signature_outfit="hoodie_headphones",
            color_palette=["#1E1E2E", "#313244", "#89B4FA", "#F9E2AF", "#A6E3A1"],
            headphones="over_ear_black",
            signature_pose="hand_on_chin_thinking",
            idle_animation="breathe_subtle",
            birthmark="left_eyebrow_small",
        ),
        voice=VoiceProfile(
            tts_engine="xtts_v2",
            voice_id="male_narrator_deep_warm",
            reference_audio="assets/voices/alex_reference.wav",
            speaking_rate=1.0,
            pitch=0.0,
            energy=1.0,
        ),
        personality=Personality(
            openness=0.75,
            conscientiousness=0.85,
            extraversion=0.45,
            agreeableness=0.7,
            neuroticism=0.35,
            work_ethic="intense",
            humor_style="dry",
            vulnerability_level=0.65,
            authority_tone="humble_expert",
            catchphrases=[
                "Here's the thing...",
                "Real talk:",
                "Nobody talks about this but...",
                "Let me show you the numbers...",
                "The algorithm doesn't care. You do.",
            ],
            filler_words=["so", "actually", "basically", "look"],
            laugh_style="short_nasal",
        ),
        backstory=Backstory(
            started_creating="2022-01-15",
            reason_started="laid_off_pandemic",
            first_game=topic.capitalize(),
            first_setup="ps4_headset_30_dollar",
            first_100_subs="2022-04-20",
            first_1000_subs="2022-08-15",
            first_dollar="2022-10-03",
            quit_job_date="2023-06-01",
            first_100k_subs="2024-02-14",
            burnout_date="2023-11-15",
            biggest_failure="course_launch_flopped",
            turning_point="hired_editor",
            partner_name="Jordan",
            editor_name="Sam",
            best_creator_friend="Casey",
        ),
    )


# Supporting cast
def create_supporting_cast() -> Dict[str, Character]:
    """Create default supporting characters."""
    from datetime import datetime
    now = datetime.now().isoformat()
    
    return {
        "sam": Character(
            id="sam",
            name="sam",
            display_name="Sam",
            archetype=CharacterArchetype.THE_EXPERT,
            role=CharacterRole.SIDEKICK,
            created_at=now,
            visual=VisualTraits(
                hair_color="blonde",
                hair_style="short_neat",
                eye_color="blue",
                skin_tone="light",
                signature_outfit="casual_tee",
                color_palette=["#1E1E2E", "#45475A", "#F5C2E7", "#FAB387"],
                glasses=True,
                headphones="earbuds",
                signature_pose="adjusting_glasses",
            ),
            voice=VoiceProfile(
                tts_engine="xtts_v2",
                voice_id="male_narrator_neutral",
                speaking_rate=1.05,
                pitch=0.1,
                energy=1.1,
            ),
            personality=Personality(
                openness=0.8,
                conscientiousness=0.9,
                extraversion=0.6,
                agreeableness=0.8,
                neuroticism=0.2,
                work_ethic="balanced",
                humor_style="sarcastic",
                vulnerability_level=0.3,
                authority_tone="expert",
                catchphrases=["Actually, the data shows...", "I optimized that.", "Ship it."],
            ),
            backstory=Backstory(
                partner_name="Alex",
                editor_name="Sam",
            ),
        ),
        
        "jordan": Character(
            id="jordan",
            name="jordan",
            display_name="Jordan",
            archetype=CharacterArchetype.THE_MENTOR,
            role=CharacterRole.MENTOR,
            created_at=now,
            visual=VisualTraits(
                hair_color="black",
                hair_style="long_tied",
                eye_color="brown",
                skin_tone="medium",
                signature_outfit="studio_shirt",
                color_palette=["#1E1E2E", "#585B70", "#CBA6F7", "#F9E2AF"],
                glasses=False,
                headphones="none",
                jewelry=["simple_ring"],
                signature_pose="arm_around_shoulder_supportive",
            ),
            voice=VoiceProfile(
                tts_engine="xtts_v2",
                voice_id="female_narrator_warm",
                speaking_rate=0.95,
                pitch=0.15,
                energy=0.9,
            ),
            personality=Personality(
                openness=0.85,
                conscientiousness=0.75,
                extraversion=0.55,
                agreeableness=0.9,
                neuroticism=0.25,
                work_ethic="balanced",
                humor_style="wholesome",
                vulnerability_level=0.5,
                authority_tone="peer",
                catchphrases=["You're doing better than you think.", "Take the break.", "I'm proud of you."],
            ),
            backstory=Backstory(
                partner_name="Alex",
            ),
        ),
        
        "casey": Character(
            id="casey",
            name="casey",
            display_name="Casey",
            archetype=CharacterArchetype.THE_EXPERIMENTER,
            role=CharacterRole.RIVAL,
            created_at=now,
            visual=VisualTraits(
                hair_color="pink",
                hair_style="bob_bangs",
                eye_color="green",
                skin_tone="light",
                signature_outfit="gaming_jersey",
                color_palette=["#1E1E2E", "#45475A", "#F5C2E7", "#94E2D5"],
                headphones="gaming_headset",
                signature_pose="victory_sign",
            ),
            voice=VoiceProfile(
                tts_engine="xtts_v2",
                voice_id="female_narrator_energetic",
                speaking_rate=1.15,
                pitch=0.2,
                energy=1.25,
            ),
            personality=Personality(
                openness=0.9,
                conscientiousness=0.6,
                extraversion=0.85,
                agreeableness=0.65,
                neuroticism=0.4,
                work_ethic="chaotic",
                humor_style="energetic",
                vulnerability_level=0.4,
                authority_tone="peer",
                catchphrases=["Bet.", "Watch this.", "I did it in ONE try."],
            ),
            backstory=Backstory(
                best_creator_friend="Alex",
            ),
        ),
        
        "community": Character(
            id="community",
            name="community",
            display_name="Chat",
            archetype=CharacterArchetype.THE_CHAOTIC,
            role=CharacterRole.COMMUNITY,
            created_at=now,
            visual=VisualTraits(
                hair_color="variable",
                hair_style="variable",
                eye_color="variable",
                skin_tone="variable",
                signature_outfit="variable",
                color_palette=["#89B4FA", "#F9E2AF", "#A6E3A1", "#F5C2E7", "#FAB387"],
                signature_pose="typing_fast",
            ),
            voice=VoiceProfile(
                tts_engine="edge",
                voice_id="multiple",
                speaking_rate=1.3,
                pitch=0.0,
                energy=1.5,
            ),
            personality=Personality(
                openness=1.0,
                conscientiousness=0.1,
                extraversion=1.0,
                agreeableness=0.3,
                neuroticism=0.8,
                work_ethic="chaotic",
                humor_style="meme",
                vulnerability_level=0.0,
                authority_tone="chaos",
                catchphrases=["POG", "COPIUM", "SKILL ISSUE", "CLIP IT", "MALDING"],
            ),
        ),
    }


# Character registry
CHARACTER_REGISTRY: Dict[str, Character] = {}


def register_character(character: Character) -> None:
    """Register a character in the global registry."""
    CHARACTER_REGISTRY[character.id] = character


def get_character(character_id: str) -> Optional[Character]:
    """Get a character by ID."""
    return CHARACTER_REGISTRY.get(character_id)


def load_character_channel(channel_dir: Path) -> Dict[str, Character]:
    """Load all characters for a channel from directory."""
    characters = {}
    char_dir = channel_dir / "characters"
    if char_dir.exists():
        for json_file in char_dir.glob("*.json"):
            try:
                char = Character.load(json_file)
                characters[char.id] = char
                register_character(char)
            except Exception as e:
                print(f"Failed to load {json_file}: {e}")
    return characters


def save_character_channel(characters: Dict[str, Character], channel_dir: Path) -> None:
    """Save all characters for a channel to directory."""
    char_dir = channel_dir / "characters"
    char_dir.mkdir(parents=True, exist_ok=True)
    for char in characters.values():
        char.save(char_dir / f"{char.id}.json")


# Initialize default characters
def init_default_characters(topic: str = "gaming") -> Dict[str, Character]:
    """Initialize and register default character set."""
    global CHARACTER_REGISTRY
    CHARACTER_REGISTRY = {}
    
    protagonist = create_default_protagonist("Alex", topic)
    register_character(protagonist)
    
    supporting = create_supporting_cast()
    for char in supporting.values():
        register_character(char)
    
    return CHARACTER_REGISTRY.copy()


__all__ = [
    "Character",
    "VisualTraits",
    "VoiceProfile",
    "Personality",
    "Backstory",
    "CharacterArchetype",
    "CharacterRole",
    "create_default_protagonist",
    "create_supporting_cast",
    "init_default_characters",
    "register_character",
    "get_character",
    "load_character_channel",
    "save_character_channel",
    "CHARACTER_REGISTRY",
]