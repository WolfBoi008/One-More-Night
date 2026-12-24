# Object classes from AP that represent different types of options that you can create
from Options import Option, FreeText, NumericOption, Toggle, DefaultOnToggle, Choice, TextChoice, Range, NamedRange, OptionGroup, PerGameCommonOptions, Visibility, OptionSet, OptionList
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

class CustomPresets(OptionList):
    """
    If you'd like to have Custom Presets enabled, choose the difficulties of Custom Presets that you'd like to do. The strings to copy paste all of the Custom Presets can be found in the zipped folder where you downloaded the apworld. Some Custom Presets have additional notes/requirements, so keep them in mind before choosing which ones you do/don't want to do!
    Valid difficulties are Easy, Intermediate, Hard, and Lunatic. Be careful since these are case sensitive!
    Also be aware that some Custom Presets might get slight difficulty changes in the future depending on feedback!

    Easy: 0 Presets (for now)
    Intermediate: 3 Presets
    Hard: 2 Presets
    Lunatic: 2 Presets
    WARNING: One of the Custom Presets in the Lunatic section is Artificial Insanity, which is considered one of if not the hardest Custom Preset currently made. ONLY ENABLE THIS TIER IF YOU ARE CONFIDENT IN YOUR SKILL.
    """
    valid_keys = frozenset(["Easy", "Intermediate", "Hard", "Lunatic"])
    default = frozenset(["Easy", "Intermediate", "Hard", "Lunatic"])

# This is called before any manual options are defined, in case you want to define your own with a clean slate or let Manual define over them
def before_options_defined(options: dict[str, Type[Option[Any]]]) -> dict[str, Type[Option[Any]]]:
    options["custom_presets"] = CustomPresets
    return options

# This is called after any manual options are defined, in case you want to see what options are defined or want to modify the defined options
def after_options_defined(options: Type[PerGameCommonOptions]):
    # To access a modifiable version of options check the dict in options.type_hints
    # For example if you want to change DLC_enabled's display name you would do:
    # options.type_hints["DLC_enabled"].display_name = "New Display Name"

    #  Here's an example on how to add your aliases to the generated goal
    # options.type_hints['goal'].aliases.update({"example": 0, "second_alias": 1})
    # options.type_hints['goal'].options.update({"example": 0, "second_alias": 1})  #for an alias to be valid it must also be in options
    options.type_hints["placeholder"].visibility = Visibility.none
    options.type_hints["fragments"].visibility = Visibility.none
    options.type_hints["coop"].visibility = Visibility.none
    options.type_hints["one_nighter_items"].visibility = Visibility.none
    options.type_hints["fishsanity_items"].visibility = Visibility.none
    options.type_hints["fishsanity_achievements"].visibility = Visibility.none
    options.type_hints["colored_fish"].visibility = Visibility.none
    options.type_hints["character_fish"].visibility = Visibility.none
    options.type_hints["rare_fish"].visibility = Visibility.none
    options.type_hints["buttonsanity_items"].visibility = Visibility.none
    options.type_hints["connection"].visibility = Visibility.none
    pass

# Use this Hook if you want to add your Option to an Option group (existing or not)
def before_option_groups_created(groups: dict[str, list[Type[Option[Any]]]]) -> dict[str, list[Type[Option[Any]]]]:
    # Uses the format groups['GroupName'] = [TotalCharactersToWinWith]
    return groups

def after_option_groups_created(groups: list[OptionGroup]) -> list[OptionGroup]:
    return groups
