from typing import Optional, Any
from BaseClasses import MultiWorld


# Use this if you want to override the default behavior of is_option_enabled
# Return True to enable the category, False to disable it, or None to use the default behavior
def before_is_category_enabled(multiworld: MultiWorld, player: int, category_name: str) -> Optional[bool]:
    from .Options import BonusStages, ShuffleMounts
    world = multiworld.worlds[player]
    if category_name == "Mounts" and world.options.mounts.value == ShuffleMounts.option_no:
        return False
    if category_name == "Egg Type" and world.options.mounts.value != ShuffleMounts.option_egg_type:
        return False
    if category_name == "Mount Type" and world.options.mounts.value != ShuffleMounts.option_mount_type:
        return False
    if category_name == "Bonus Stages" and world.options.bonus_stages == BonusStages.option_no:
        return False
    return None

# Use this if you want to override the default behavior of is_option_enabled
# Return True to enable the item, False to disable it, or None to use the default behavior
def before_is_item_enabled(multiworld: MultiWorld, player: int, item:  dict[str, Any]) -> Optional[bool]:
    return None

# Use this if you want to override the default behavior of is_option_enabled
# Return True to enable the location, False to disable it, or None to use the default behavior
def before_is_location_enabled(multiworld: MultiWorld, player: int, location:  dict[str, Any]) -> Optional[bool]:
    return None

# Use this if you want to override the default behavior of is_option_enabled
# Return True to enable the event, False to disable it, or None to use the default behavior
def before_is_event_enabled(multiworld: MultiWorld, player: int, event:  dict[str, Any]) -> Optional[bool]:
    return None
