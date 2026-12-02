from dataclasses import dataclass
from functools import cached_property
from Options import PerGameCommonOptions, StartInventoryPool, Choice, Range, Toggle, OptionCounter
from .items import item_table, TRAP_ID_START, TRAP_ID_END


# ============================================================
# Completion Goal
# ============================================================

class CompletionCondition(Choice):
    """Set your goal for completion!"""
    display_name = "Completion Condition"
    option_complete_specific_mission = 1
    option_complete_number_of_missions = 2
    default = 1

class SpecificMissionForCompletion(Choice):
    """Set the specific mission to complete for the 'Complete Specific Mission' completion condition."""
    display_name = "Specific Mission for Completion"
    option_defeat_robot_in_mines = 25
    option_defeat_errol_in_factory = 60
    option_defeat_final_boss = 71
    default = 71

class NumberOfMissionsForCompletion(Range):
    """Set the number of missions to complete for the 'Complete Number of Missions' completion condition."""
    display_name = "Number of Missions for Completion"
    range_start = 5
    range_end = 107
    default = 60


# ============================================================
# Location Checks
# ============================================================

class LocationCheckMode(Choice):
    """Choose how location checks are distributed across missions.
    - Single Check Per Mission: uses the "Checks Per Mission" option to determine a uniform number of checks per mission.
    - Dual Checks: each mission has 1 check for completing it, plus 1 additional check per unique reward it grants
    in the vanilla game."""
    display_name = "Location Check Mode"
    option_single_check_per_mission = 1
    option_dual_checks = 2
    default = 2

class ChecksPerMission(Range):
    """Set the number of Archipelago checks each mission gives. Only used if Location Check Mode is set to
    'Single Check Per Mission'."""
    display_name = "Checks Per Mission"
    range_start = 1
    range_end = 10
    default = 3

class MinigameMedalChecks(Toggle):
    """If enabled, earning bronze, silver, and gold medals in minigames becomes
    a location check for each medal tier. This adds 3 new locations per eligible minigame."""
    display_name = "Minigame Medal Checks"


# ============================================================
# Items
# ============================================================

class RandomizeDaxter(Toggle):
    """If enabled, Daxter is shuffled into the item pool and you start the game without him.
    Without Daxter, you cannot use your gun while driving a vehicle.
    If disabled, you start the game with Daxter."""
    display_name = "Randomize Daxter"


# ============================================================
# Orbsanity
# ============================================================

class Orbsanity(Toggle):
    """If enabled, Precursor Orbs are randomized. Orbs are collected in bundles, and picking up all orbs
    in a bundle sends an Archipelago check instead of granting Orbs directly. Orb Bundle items received
    from Archipelago grant a full bundle's worth of Orbs at once."""
    display_name = "Orbsanity"

class OrbsPerBundle(Choice):
    """Set how many Precursor Orbs make up one Orbsanity bundle/check. Only used if Orbsanity is enabled."""
    display_name = "Orbs Per Bundle"
    option_1_orb = 1
    option_10_orbs = 10
    option_12_orbs = 12
    option_20_orbs = 20
    option_25_orbs = 25
    option_40_orbs = 40
    option_50_orbs = 50
    option_75_orbs = 75
    option_100_orbs = 100
    option_120_orbs = 120
    option_200_orbs = 200
    default = 20


# ============================================================
# Burning Bush Costs
# ============================================================

class RandomizeBurningBushCost(Toggle):
    """If enabled, the Skull Gem cost to start Burning Bush side missions will be randomized per mission type."""
    display_name = "Randomize Burning Bush Cost"

class BurningBushCostGetTo(Range):
    """Skull Gem cost for Get-To Burning Bush missions (vanilla: 4). Only used if Randomize Burning Bush Cost is enabled."""
    display_name = "Burning Bush Cost - Find Orb Missions"
    range_start = 0
    range_end = 100
    default = 4

class BurningBushCostRace(Range):
    """Skull Gem cost for Race/Chase Burning Bush missions (vanilla: 8). Only used if Randomize Burning Bush Cost is enabled."""
    display_name = "Burning Bush Cost - Race/Chase Missions"
    range_start = 0
    range_end = 100
    default = 8

class BurningBushCostOther(Range):
    """Skull Gem cost for other Burning Bush missions (vanilla: 12). Only used if Randomize Burning Bush Cost is enabled."""
    display_name = "Burning Bush Cost - Other Missions"
    range_start = 0
    range_end = 100
    default = 12


# ============================================================
# Cosmetic / Misc
# ============================================================

class JakIsJak2(Toggle):
    """Changes Jak's model to his Jak II appearance. WARNING: Shadows are a bit broken, and you won't see things like armor on Jak."""
    display_name = "Jak is Jak 2"


# ============================================================
# Traps
# ============================================================

class PercentOfFillerItemsReplacedWithTraps(Range):
    """
    Set the percentage of filler to be replaced with traps. This does not affect your progressive items.
    If this value is greater than the number of filler items, then they will all be replaced with traps.
    """
    display_name = "Percent of Filler Items Replaced with Traps"
    range_start = 0
    range_end = 100
    default = 0

class TrapEffectDuration(Range):
    """
    The length of time, in seconds, that a trap will last.
    """
    display_name = "Trap Effect Duration"
    range_start = 5
    range_end = 60
    default = 30

class TrapWeights(OptionCounter):
    """
    The list of traps, and corresponding weights that will be randomly added to the item pool. A trap with a weight of
    10 is twice as likely to appear than a trap with a weight of 5. Set a trap with a weight of 0 to prevent that trap
    appearing altogether. If all weights are 0, no traps are created, overriding the value of "Percent of Filler Items
    Replaced with Traps".
    """
    display_name = "Trap Weights"
    min = 0
    traps = [trap for key, trap in item_table.items() if TRAP_ID_START <= key <= TRAP_ID_END]
    default = {trap.name: 1 for trap in traps}
    valid_keys = sorted({trap.name for trap in traps})

    @cached_property
    def weighted_pair(self) -> tuple[list[str], list[int]]:
        return list(self.value.keys()), list(self.value.values())


# ============================================================
# Option Set
# ============================================================

@dataclass
class Jak3Options(PerGameCommonOptions):
    jak_3_completion_condition: CompletionCondition
    specific_mission_for_completion: SpecificMissionForCompletion
    number_of_missions_for_completion: NumberOfMissionsForCompletion
    checks_per_mission: ChecksPerMission
    location_check_mode: LocationCheckMode
    minigame_medal_checks: MinigameMedalChecks
    randomize_daxter: RandomizeDaxter
    orbsanity: Orbsanity
    orbs_per_bundle: OrbsPerBundle
    randomize_burning_bush_cost: RandomizeBurningBushCost
    burning_bush_cost_get_to: BurningBushCostGetTo
    burning_bush_cost_race: BurningBushCostRace
    burning_bush_cost_other: BurningBushCostOther
    jak_is_jak2: JakIsJak2
    percent_filler_replaced_with_traps: PercentOfFillerItemsReplacedWithTraps
    trap_effect_duration: TrapEffectDuration
    trap_weights: TrapWeights
    start_inventory_from_pool: StartInventoryPool