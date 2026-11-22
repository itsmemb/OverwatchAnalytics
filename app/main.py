import json
from pathlib import Path

from overfast import get_all_player_data, get_player_stats_summary
from transform import parse_player_data

# In the target BattleTag, replace '#' with a '-'
player_id = "DDDKay-1354"
gamemode = "competitive"  # can be "quickplay" or "competitive"
platform = "pc"  # can be "pc" or "console"

# request data from different endpoints
all_player_data = get_all_player_data(player_id, gamemode, platform)
player_stats_summary = get_player_stats_summary(player_id, gamemode, platform)

if all_player_data is None or player_stats_summary is None:
    print("Failed to retrieve player data.")
else:
    # parse the data
    player_stats = parse_player_data(player_id, all_player_data, player_stats_summary, gamemode, platform)

    # print the parsed data in a readable format
    print(json.dumps(player_stats, indent=4))

    path = Path("OverwatchAnalytics/data")
    path.mkdir(parents=True, exist_ok=True)
    file_path = path / "data.json"
    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(player_stats, file, indent=4)