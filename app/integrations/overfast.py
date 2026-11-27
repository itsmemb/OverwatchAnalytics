import requests

# Below are links to different endpoints of the Overfast API that can be used to retrieve player data.
# Useful params include: gamemode (quickplay, competitive), platform (pc, console)
# Search for a specific player: https://overfast-api.tekrop.fr/players
# Get player summary: https://overfast-api.tekrop.fr/players/{player_id}/summary
# Get player stats summary: https://overfast-api.tekrop.fr/players/{player_id}/stats/summary
# Get player career stats: https://overfast-api.tekrop.fr/players/{player_id}/stats/career
# Get player stats with labels: https://overfast-api.tekrop.fr/players/{player_id}/stats
# Get all player data: https://overfast-api.tekrop.fr/players/{player_id}

base_url = "https://overfast-api.tekrop.fr"

def get_all_player_data(player_id, gamemode, platform):
    url = f"{base_url}/players/{player_id}"
    params = {"gamemode": gamemode, "platform": platform}
    return http_request_helper(url, params=params)

def get_player_stats_summary(player_id, gamemode, platform):
    url = f"{base_url}/players/{player_id}/stats/summary"
    params = {"gamemode": gamemode, "platform": platform}
    return http_request_helper(url, params=params)

def get_list_of_heroes():
    url = f"{base_url}/heroes"
    return http_request_helper(url)

def http_request_helper(url, params=None):
    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()  # Raise an exception for HTTP errors
        return response.json()
    except requests.exceptions.Timeout:
        print("The request timed out.")
        return None
    except requests.exceptions.RequestException as e:
        print(f"An error occurred: {e}")
        return None