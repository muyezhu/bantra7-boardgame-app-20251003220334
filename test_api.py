import requests
import json

BASE_URL = "http://0.0.0.0:8080"

def create_label(name):
    url = f"{BASE_URL}/labels/"
    payload = {"name": name}
    response = requests.post(url, json=payload)
    response.raise_for_status()
    return response.json()

def create_game(game_data):
    url = f"{BASE_URL}/games/"
    response = requests.post(url, json=game_data)
    response.raise_for_status()
    return response.json()

def get_game(game_id):
    url = f"{BASE_URL}/games/{game_id}"
    response = requests.get(url)
    response.raise_for_status()
    return response.json()

def main():
    try:
        # Create a label
        print("Creating label...")
        label = create_label("Cooperative")
        print(f"Label created: {label}")
        label_id = label["id"]

        # Create a game with the label
        print("Creating game...")
        game_data = {
            "name": "Pandemic",
            "editor_name": "Z-Man Games",
            "min_players": 2,
            "max_players": 4,
            "min_age": 8,
            "mean_duration": 45,
            "labels": [label_id]
        }
        game = create_game(game_data)
        print(f"Game created: {game}")
        game_id = game["id"]

        # Verify the game
        print("Verifying game...")
        retrieved_game = get_game(game_id)
        print(f"Retrieved game: {retrieved_game}")

        assert retrieved_game["name"] == "Pandemic"
        assert len(retrieved_game["labels"]) == 1
        assert retrieved_game["labels"][0]["name"] == "Cooperative"

        print("API test successful!")

    except requests.exceptions.RequestException as e:
        print(f"An error occurred: {e}")
        if e.response:
            print(f"Response content: {e.response.text}")

if __name__ == "__main__":
    main()