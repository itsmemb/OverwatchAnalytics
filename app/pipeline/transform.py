from datetime import UTC, datetime


def parse_player_data(player_id, gamemode, platform, all_player_data, player_stats_summary):
    # get up to 10 of the most played heroes for the player in the selected gamemode and platform
    hero_list = all_player_data["stats"][platform][gamemode]["heroes_comparisons"]["time_played"]["values"][:10]
    most_played_heroes = [
        hero["hero"]
        for hero in hero_list
    ]

    collected_at = datetime.now(UTC).isoformat(timespec="seconds")
    player_stats = {"player": {"battletag": player_id, "platform": platform, "gamemode": gamemode, "collected_at": collected_at},
                    "general": {},
                    "heroes": {}}

    # record general player stats
    for stat_name, stat_value in player_stats_summary["general"].items():
        player_stats["general"][stat_name] = stat_value

    # record stats for each hero. we can calculate winrate, so skip it
    for hero in most_played_heroes:
        player_stats["heroes"][hero] = {}
        for stat_name, stat_value in player_stats_summary["heroes"][hero].items():
                if stat_name == "winrate":
                     continue
                player_stats["heroes"][hero][stat_name] = stat_value

    return player_stats