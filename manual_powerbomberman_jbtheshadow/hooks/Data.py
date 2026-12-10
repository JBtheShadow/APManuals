bombers = []
stages = []
stage_columns = [
    { "header": "SS", "suffix": "S", "mode": "Survival Battle" },
    { "header": "SC", "suffix": "C", "mode": "Survival Battle" },
    { "header": "SB", "suffix": "B", "mode": "Survival Battle" },
    { "header": "SN", "suffix": "N", "mode": "Survival Battle" },
    { "header": "SV", "suffix": "", "mode": "Survival Battle" },
    { "header": "RS", "suffix": "S", "mode": "Reversi Battle" },
    { "header": "RC", "suffix": "C", "mode": "Reversi Battle" },
    { "header": "RB", "suffix": "B", "mode": "Reversi Battle" },
    { "header": "RN", "suffix": "N", "mode": "Reversi Battle" },
    { "header": "RV", "suffix": "", "mode": "Reversi Battle" },
    { "header": "DS", "suffix": "S", "mode": "Dodge Battle" },
    { "header": "DC", "suffix": "C", "mode": "Dodge Battle" },
    { "header": "DB", "suffix": "B", "mode": "Dodge Battle" },
    { "header": "DN", "suffix": "N", "mode": "Dodge Battle" },
    { "header": "DV", "suffix": "", "mode": "Dodge Battle" },
    { "header": "HS", "suffix": "S", "mode": "Hyper Battle" },
    { "header": "HC", "suffix": "C", "mode": "Hyper Battle" },
    { "header": "HB", "suffix": "B", "mode": "Hyper Battle" },
    { "header": "HN", "suffix": "N", "mode": "Hyper Battle" },
    { "header": "HV", "suffix": "", "mode": "Hyper Battle" },
    { "header": "KS", "suffix": "S", "mode": "King Battle" },
    { "header": "KC", "suffix": "C", "mode": "King Battle" },
    { "header": "KB", "suffix": "B", "mode": "King Battle" },
    { "header": "KN", "suffix": "N", "mode": "King Battle" },
    { "header": "KV", "suffix": "", "mode": "King Battle" },
    { "header": "SS", "suffix": "S", "mode": "Battle Royale" }, # Yes, Battle Royale stages are the same
    { "header": "SC", "suffix": "C", "mode": "Battle Royale" }, # as Survival Battle ones
    { "header": "SB", "suffix": "B", "mode": "Battle Royale" }, #
    { "header": "SN", "suffix": "N", "mode": "Battle Royale" }, # Dupping the columns here saves adding another if later
    { "header": "SV", "suffix": "", "mode": "Battle Royale" },
    { "header": "WV", "suffix": "", "mode": "Wide Arena" },
]
# stage_counts = {
#     "Survival Battle": { "stages": 66, "variations": 587, "free": 521 },
#     "Reversi Battle": { "stages": 27, "variations": 238, "free": 211 },
#     "Dodge Battle": { "stages": 37, "variations": 180, "free": 143 },
#     "Hyper Battle": { "stages": 29, "variations": 62, "free": 33 },
#     "King Battle": { "stages": 19, "variations": 39, "free": 20 },
#     "Battle Royale": { "stages": 66, "variations": 587, "free": 521 },
#     "Wide Arena": { "stages": 15, "variations": 65, "free": 50 }
# }
stage_counts = {
    "Survival Battle": { "stages": 0, "variations": 0, "free": 0 },
    "Reversi Battle": { "stages": 0, "variations": 0, "free": 0 },
    "Dodge Battle": { "stages": 0, "variations": 0, "free": 0 },
    "Hyper Battle": { "stages": 0, "variations": 0, "free": 0 },
    "King Battle": { "stages": 0, "variations": 0, "free": 0 },
    "Battle Royale": { "stages": 0, "variations": 0, "free": 0 },
    "Wide Arena": { "stages": 0, "variations": 0, "free": 0 }
}
handicap_counts = {
    "useful": 16,
    "all": 43
}

# called after the game.json file has been loaded
def after_load_game_file(game_table: dict) -> dict:
    from ..Helpers import load_data_csv
    global bombers, stages
    bombers = load_data_csv("csv", "bombers.csv")
    stages = load_data_csv("csv", "stages.csv")
    return game_table

# called after the items.json file has been loaded, before any item loading or processing has occurred
# if you need access to the items after processing to add ids, etc., you should use the hooks in World.py
def after_load_item_file(item_table: list) -> list:
    #region Stage Items
    for row in stages:
        item = {
            "name": row["Name"],
            "category": ["Battle Stages"],
            "progression": True
        }

        if row["SS"] or row["SC"] or row["SB"] or row["SN"] or row["SV"]:
            item["category"].append("Battle Stages - Survival Battle")
            item["category"].append("Battle Stages - Battle Royale")
            stage_counts["Survival Battle"]["stages"] += 1
            stage_counts["Survival Battle"]["variations"] += (
                int(row["SS"] or "0") + int(row["SC"] or "0") + int(row["SB"] or "0") + int(row["SN"] or "0") + int(row["SV"] or "0")
            )

        if row["RS"] or row["RC"] or row["RB"] or row["RN"] or row["RV"]:
            item["category"].append("Battle Stages - Reversi Battle")
            stage_counts["Reversi Battle"]["stages"] += 1
            stage_counts["Reversi Battle"]["variations"] += (
                int(row["RS"] or "0") + int(row["RC"] or "0") + int(row["RB"] or "0") + int(row["RN"] or "0") + int(row["RV"] or "0")
            )

        if row["DS"] or row["DC"] or row["DB"] or row["DN"] or row["DV"]:
            item["category"].append("Battle Stages - Dodge Battle")
            stage_counts["Dodge Battle"]["stages"] += 1
            stage_counts["Dodge Battle"]["variations"] += (
                int(row["DS"] or "0") + int(row["DC"] or "0") + int(row["DB"] or "0") + int(row["DN"] or "0") + int(row["DV"] or "0")
            )

        if row["HS"] or row["HC"] or row["HB"] or row["HN"] or row["HV"]:
            item["category"].append("Battle Stages - Hyper Battle")
            stage_counts["Hyper Battle"]["stages"] += 1
            stage_counts["Hyper Battle"]["variations"] += (
                int(row["HS"] or "0") + int(row["HC"] or "0") + int(row["HB"] or "0") + int(row["HN"] or "0") + int(row["HV"] or "0")
            )

        if row["KS"] or row["KC"] or row["KB"] or row["KN"] or row["KV"]:
            item["category"].append("Battle Stages - King Battle")
            stage_counts["King Battle"]["stages"] += 1
            stage_counts["King Battle"]["variations"] += (
                int(row["KS"] or "0") + int(row["KC"] or "0") + int(row["KB"] or "0") + int(row["KN"] or "0") + int(row["KV"] or "0")
            )

        if row["WV"]:
            item["category"].append("Battle Stages - Wide Arena")
            stage_counts["Wide Arena"]["stages"] += 1
            stage_counts["Wide Arena"]["variations"] += int(row["WV"] or "0")
        
        item_table.append(item)

    stage_counts["Battle Royale"] = stage_counts["Survival Battle"]
    for mode in stage_counts.keys():
        stage_counts[mode]["free"] = stage_counts[mode]["variations"] - stage_counts[mode]["stages"]
    #endregion Stage Items

    #region Bomber Items
    for row in bombers:
        item = {
            "name": row["Name"],
            "category": [
                "Bombers",
                f"Bombers - {row["Group"]}"
            ],
            "progression_skip_balancing": True
        }

        item_table.append(item)
    #endregion Bomber Items
    return item_table

# NOTE: Progressive items are not currently supported in Manual. Once they are,
#       this hook will provide the ability to meaningfully change those.
def after_load_progressive_item_file(progressive_item_table: list) -> list:
    return progressive_item_table

# called after the locations.json file has been loaded, before any location loading or processing has occurred
# if you need access to the locations after processing to add ids, etc., you should use the hooks in World.py
def after_load_location_file(location_table: list) -> list:
    #region Stage Locations
    for row in stages:
        stage_name = row["Name"]
        for column in stage_columns:
            count, suffix, mode = row[column["header"]], column["suffix"], column["mode"]
            if count == "":
                continue
            for number in range(1, int(count) + 1):
                if mode == "Wide Arena":
                    location_name = f"Clear Wide Arena Stage '{stage_name}-{suffix}{number}'"
                else:
                    location_name = f"Clear Stage '{stage_name}-{suffix}{number} in {mode}'"
                location_table.append({
                    "name": location_name,
                    "category": [
                        "Battle Stages",
                        f"Battle Stages - {mode}",
                        f"Battle Stages - {stage_name}"
                    ],
                    "requires": f"|{mode}| AND |{stage_name}|"
                })
    #endregion
    return location_table

# called after the events.json file has been loaded, before any processing has occurred
# If you need access to the events after processing, you should use the hooks in World.py
def after_load_event_file(event_table: list) -> list:
    return event_table

# called after the regions.json file has been loaded, before any location loading or processing has occurred
# if you need access to the locations after processing to add ids, etc., you should use the hooks in World.py
def after_load_region_file(region_table: dict) -> dict:
    return region_table

# called after the categories.json file has been loaded
def after_load_category_file(category_table: dict) -> dict:
    return category_table

# called after the categories.json file has been loaded
def after_load_option_file(option_table: dict) -> dict:
    # option_table["core"] is the dictionary of modification of existing options
    # option_table["user"] is the dictionary of custom options
    return option_table

# called after the meta.json file has been loaded and just before the properties of the apworld are defined. You can use this hook to change what is displayed on the webhost
# for more info check https://github.com/ArchipelagoMW/Archipelago/blob/main/docs/world%20api.md#webworld-class
def after_load_meta_file(meta_table: dict) -> dict:
    return meta_table
