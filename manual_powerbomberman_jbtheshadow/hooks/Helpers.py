from typing import Optional, Any
from BaseClasses import MultiWorld


# Use this if you want to override the default behavior of is_option_enabled
# Return True to enable the category, False to disable it, or None to use the default behavior
def before_is_category_enabled(multiworld: MultiWorld, player: int, category_name: str) -> Optional[bool]:
    # world = multiworld.worlds[player]
    # if category_name == "Collectables":
    #     if (not world.options.wide_arena.value and
    #         not world.options.survival_battle.value and
    #         not world.options.reversi_battle.value and
    #         world.options.dodge_battle.value and
    #         not world.options.hyper_battle.value and
    #         not world.options.king_battle.value and
    #         not world.options.battle_royale.value
    #     ):
    #         return False
    return None

# Use this if you want to override the default behavior of is_option_enabled
# Return True to enable the item, False to disable it, or None to use the default behavior
def before_is_item_enabled(multiworld: MultiWorld, player: int, item:  dict[str, Any]) -> Optional[bool]:
    # world = multiworld.worlds[player]

    # if item["name"] == "Wide Arena":
    #     return world.options.wide_arena.value
    # if item["name"] == "Survival Battle":
    #     return world.options.survival_battle.value
    # if item["name"] == "Reversi Battle":
    #     return world.options.reversi_battle.value
    # if item["name"] == "Dodge Battle":
    #     return world.options.dodge_battle.value
    # if item["name"] == "Hyper Battle":
    #     return world.options.hyper_battle.value
    # if item["name"] == "King Battle":
    #     return world.options.king_battle.value
    # if item["name"] == "Battle Royale":
    #     return world.options.battle_royale.value
    # if "Battle Stages" in item["category"]:
    #     if world.options.wide_arena.value and "Battle Stages - Wide Arena" in item["category"]:
    #         return True
    #     if world.options.survival_battle.value and "Battle Stages - Survival Battle" in item["category"]:
    #         return True
    #     if world.options.reversi_battle.value and "Battle Stages - Reversi Battle" in item["category"]:
    #         return True
    #     if world.options.dodge_battle.value and "Battle Stages - Dodge Battle" in item["category"]:
    #         return True
    #     if world.options.hyper_battle.value and "Battle Stages - Hyper Battle" in item["category"]:
    #         return True
    #     if world.options.king_battle.value and "Battle Stages - King Battle" in item["category"]:
    #         return True
    #     if world.options.battle_royale.value and "Battle Stages - Battle Royale" in item["category"]:
    #         return True
    #     return False
    # if "Bombers" in item["category"]:
    #     return item["name"] in world.chosen_bombers 
    return None

# Use this if you want to override the default behavior of is_option_enabled
# Return True to enable the location, False to disable it, or None to use the default behavior
def before_is_location_enabled(multiworld: MultiWorld, player: int, location:  dict[str, Any]) -> Optional[bool]:
    # world = multiworld.worlds[player]
    # if "Battle Stages" in location["category"]:
    #     if world.options.wide_arena.value and "Battle Stages - Wide Arena" in location["category"]:
    #         return True
    #     if world.options.survival_battle.value and "Battle Stages - Survival Battle" in location["category"]:
    #         return True
    #     if world.options.reversi_battle.value and "Battle Stages - Reversi Battle" in location["category"]:
    #         return True
    #     if world.options.dodge_battle.value and "Battle Stages - Dodge Battle" in location["category"]:
    #         return True
    #     if world.options.hyper_battle.value and "Battle Stages - Hyper Battle" in location["category"]:
    #         return True
    #     if world.options.king_battle.value and "Battle Stages - King Battle" in location["category"]:
    #         return True
    #     if world.options.battle_royale.value and "Battle Stages - Battle Royale" in location["category"]:
    #         return True
    #     return False
    return None

# Use this if you want to override the default behavior of is_option_enabled
# Return True to enable the event, False to disable it, or None to use the default behavior
def before_is_event_enabled(multiworld: MultiWorld, player: int, event:  dict[str, Any]) -> Optional[bool]:
    return None
