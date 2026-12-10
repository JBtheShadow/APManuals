# Object classes from AP that represent different types of options that you can create
from Options import Option, FreeText, NumericOption, Toggle, DefaultOnToggle, Choice, TextChoice, Range, NamedRange, OptionGroup, PerGameCommonOptions
# These helper methods allow you to determine if an option has been set, or what its value is, for any player in the multiworld
from ..Helpers import is_option_enabled, get_option_value
from typing import Type, Any


####################################################################
# NOTE: At the time that options are created, Manual has no concept of the multiworld or its own world.
#       Options are defined before the world is even created.
#
# Example of creating your own option:
#
#   class MakeThePlayerOP(Toggle):
#       """Should the player be overpowered? Probably not, but you can choose for this to do... something!"""
#       display_name = "Make me OP"
#
#   options["make_op"] = MakeThePlayerOP
#
#
# Then, to see if the option is set, you can call is_option_enabled or get_option_value.
#####################################################################


# To add an option, use the before_options_defined hook below and something like this:
#   options["total_characters_to_win_with"] = TotalCharactersToWinWith
#
class TotalCharactersToWinWith(Range):
    """Instead of having to beat the game with all characters, you can limit locations to a subset of character victory locations."""
    display_name = "Number of characters to beat the game with before victory"
    range_start = 10
    range_end = 50
    default = 50

class IncludeOnline(Toggle):
    """Includes the Invisibility and Blast Lens collectables only found in online matches."""
    display_name = "Include Online-Only Items"

class IncludeDetrimental(Toggle):
    """Includes the Bomb Down, Fire Down, Geta, Skull and Salt Bomb collectables."""
    display_name = "Include Detrimental Items"

class IncludeHandicaps(DefaultOnToggle):
    """Includes useful handicaps to make matches easier at the start. 
    For Louie or collectible handicaps you can only use the ones you've unlocked from their respective categories."""
    display_name = "Include Handicaps"

class StartingBombers(NamedRange):
    """Sets how many bombers to receive at the start of the run."""
    display_name = "Number of Starting Bombers"
    range_start = 2
    range_end = 12
    special_range_names = {
        "minimum": 2,
        "default": 6,
        "max_standard": 8,
        "max_wide": 12
    }
    default = special_range_names["default"]

class TotalBombers(NamedRange):
    """Sets how many bombers will be included in the multiworld, and in turn, how many bombers you need to goal."""
    display_name = "Total Number of Bombers"
    range_start = 15
    range_end = 748
    special_range_names = {
        "minimum": 15,
        "some": 30,
        "several": 50,
        "a lot": 100,
        "too many": 300,
        "all": 748
    }
    default = special_range_names["some"]

class WideArena(Toggle):
    """15 stages, 65 stage variations total."""
    display_name = "Include Wide Arena Matches"

class SurvivalBattle(DefaultOnToggle):
    """66 stages, 587 stage variations total."""
    display_name = "Include Survival Battle Matches"

class ReversiBattle(Toggle):
    """27 stages, 238 stage variations total."""
    display_name = "Include Reversi Battle Matches"

class DodgeBattle(Toggle):
    """37 stages, 180 stage variations total."""
    display_name = "Include Dodge Battle Matches"

class HyperBattle(Toggle):
    """29 stages, 62 stage variations total."""
    display_name = "Include Hyper Battle Matches"

class KingBattle(Toggle):
    """19 stages, 39 stage variations total."""
    display_name = "Include King Battle Matches"

class BattleRoyale(Toggle):
    """66 stages, 587 stage variations total, same as survival battle."""
    display_name = "Include Battle Royale Matches"

# This is called before any manual options are defined, in case you want to define your own with a clean slate or let Manual define over them
def before_options_defined(options: dict[str, Type[Option[Any]]]) -> dict[str, Type[Option[Any]]]:
    options["wide_arena"] = WideArena
    options["survival_battle"] = SurvivalBattle
    options["reversi_battle"] = ReversiBattle
    options["dodge_battle"] = DodgeBattle
    options["hyper_battle"] = HyperBattle
    options["king_battle"] = KingBattle
    options["battle_royale"] = BattleRoyale
    options["include_online"] = IncludeOnline
    options["include_detrimental"] = IncludeDetrimental
    options["include_handicaps"] = IncludeHandicaps
    options["starting_bombers"] = StartingBombers
    options["total_bombers"] = TotalBombers
    return options

# This is called after any manual options are defined, in case you want to see what options are defined or want to modify the defined options
def after_options_defined(options: Type[PerGameCommonOptions]):
    # To access a modifiable version of options check the dict in options.type_hints
    # For example if you want to change DLC_enabled's display name you would do:
    # options.type_hints["DLC_enabled"].display_name = "New Display Name"

    #  Here's an example on how to add your aliases to the generated goal
    # options.type_hints['goal'].aliases.update({"example": 0, "second_alias": 1})
    # options.type_hints['goal'].options.update({"example": 0, "second_alias": 1})  #for an alias to be valid it must also be in options

    pass

# Use this Hook if you want to add your Option to an Option group (existing or not)
def before_option_groups_created(groups: dict[str, list[Type[Option[Any]]]]) -> dict[str, list[Type[Option[Any]]]]:
    # Uses the format groups['GroupName'] = [TotalCharactersToWinWith]
    return groups

def after_option_groups_created(groups: list[OptionGroup]) -> list[OptionGroup]:
    return groups
