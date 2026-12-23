from dataclasses import dataclass
from Options import Choice, PerGameCommonOptions, Toggle, Range

class GameplayMode(Choice):
    """Which events hold medals.
    All Medals: races and crashes. Race Medals: races only. Crash Medals: crashes only."""
    display_name = "Gameplay Mode"
    option_all_medals = 0
    option_race_medals = 1
    option_crash_medals = 2
    default = 0

class RequiredMedalType(Choice):
    """Medal you need to earn in an event for it to count towards the goal."""
    display_name = "Required Medal Type"
    option_bronze = 0
    option_silver = 1
    option_gold = 2
    default = 2

class GeneratedEvents(Range):
    """Number of events placed in the multiworld (up to 173 in All Mode, 73 in Race Mode, 100 in Crash Mode)."""
    range_start = 1
    range_end = 173
    default = 173
    display_name = "Generated Events Count"

class RequiredMedals(Range):
    """Number of medals of the required type needed to complete the game."""
    range_start = 1
    range_end = 173
    default = 173
    display_name = "Required Medals Count"

class EnableSignatures(Toggle):
    """Add the 20 Signature Takedowns as locations (All Mode or Race Mode only)."""
    display_name = "Enable Signature Takedowns"

class EnableHeadlines(Toggle):
    """Add the 10 Crash Headlines as locations (All Mode or Crash Mode only)."""
    display_name = "Enable Crash Headlines"

class DeathLink(Toggle):
    """When you die, everyone dies. Requires the pnach file."""
    display_name = "DeathLink"
    default = 0


@dataclass
class Burnout3Options(PerGameCommonOptions):
    gameplay_mode: GameplayMode
    medal_type: RequiredMedalType
    generated_events: GeneratedEvents
    required_medals: RequiredMedals
    enable_signatures: EnableSignatures
    enable_headlines: EnableHeadlines
    death_link: DeathLink
    