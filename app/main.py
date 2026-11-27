import json

from dotenv import load_dotenv

from app.database.seed import populate_heroes_table
from app.pipeline.extract import extract_data
from app.pipeline.load import load_player_data
from app.pipeline.transform import parse_player_data


def main():
    load_dotenv()
    populate_heroes_table()

    # In the target BattleTag, replace '#' with a '-'
    player_id = "DDDKay-1354"
    gamemode = "competitive"  # can be "quickplay" or "competitive"
    platform = "pc"  # can be "pc" or "console"

    # request data from different endpoints using overfast.py functions
    all_player_data, player_stats_summary = extract_data(player_id, gamemode, platform)

    if all_player_data is None or player_stats_summary is None:
        print("Failed to retrieve data.")
    else:
        # parse the data
        player_stats = parse_player_data(player_id, gamemode, platform, all_player_data, player_stats_summary)
        load_player_data(player_stats)

        # print the parsed data in a readable format
        print(json.dumps(player_stats, indent=4, ensure_ascii=False))

if __name__ == "__main__":
    main()