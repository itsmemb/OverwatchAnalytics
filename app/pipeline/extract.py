from app.integrations.overfast import (
    get_all_player_data,
    get_player_stats_summary,
)


def extract_data(player_id, gamemode, platform):
    all_player_data = get_all_player_data(player_id, gamemode, platform)
    player_stats_summary = get_player_stats_summary(player_id, gamemode, platform)

    return all_player_data, player_stats_summary