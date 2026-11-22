from datetime import datetime


def parse_player_data(player_id, all_player_data, player_stats_summary, gamemode, platform):
    # get up to 10 of the most played heroes for the player in the selected gamemode and platform
    hero_list = all_player_data["stats"][platform][gamemode]["heroes_comparisons"]["time_played"]["values"][:10]
    most_played_heroes = [
        hero["hero"]
        for hero in hero_list
    ]

    local_time = datetime.now().astimezone()
    player_stats = {"player": {"battletag": player_id, "platform": platform, "gamemode": gamemode, "collected_at": local_time.isoformat(timespec="seconds")},
                    "general": {},
                    "heroes": {}}

    for stat_name, stat_value in player_stats_summary["general"].items():
        player_stats["general"][stat_name] = stat_value

    for hero in most_played_heroes:
        # stat groups indicies: 0: hero specific, 1: best, 2: average, 3: game, 4: combat, 5: assists
        hero_stats = all_player_data["stats"][platform][gamemode]["career_stats"][hero][2]["stats"]
        player_stats["heroes"][hero] = {}
        for stat in hero_stats:
            stat_name = stat["key"]
            stat_value = stat["value"]
            key = stat_name
            player_stats["heroes"][hero][key] = stat_value

    return player_stats