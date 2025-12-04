import random
from data import locations
from characters import player, villains

def get_random_villain_and_path():
    """Selects a random villain and creates a random path for them."""
    villain = random.choice(villains)
    path = random.sample(list(locations.keys()), 3)
    villain["path"] = path
    villain["location"] = path[-1]
    return villain

def get_clue(current_location, villain_path):
    """Gets a clue for the villain's next location."""
    if current_location in villain_path:
        next_location_index = villain_path.index(current_location) + 1
        if next_location_index < len(villain_path):
            next_location = villain_path[next_location_index]
            return locations[current_location]["clues"][next_location]
    return "You search for clues, but find nothing."

def travel(location):
    """Moves the player to a new location."""
    if location in locations:
        player["location"] = location
        return True
    return False

def main():
    """The main game loop."""
    villain = get_random_villain_and_path()
    stolen_artifact = villain["stolen_artifact"]
    player["location"] = villain["path"][0]  # Start the player at the first location in the villain's path

    print(f"Oh no! {villain['name']} has stolen {stolen_artifact}!")
    print(f"Your mission is to track them down and recover the artifact.")

    while True:
        current_location = player["location"]
        print(f"\nYou are currently in {current_location}.")
        print(locations[current_location]["description"])
        print(f"Did you know? {locations[current_location]['fact']}")

        if current_location == villain["location"]:
            print(f"\nYou've found {villain['name']}!")
            print(f"You have recovered {stolen_artifact} and saved the day!")
            break

        clue = get_clue(current_location, villain["path"])
        print(f"Clue: {clue}")

        print("\nWhere would you like to travel to?")
        for location in locations:
            if location != current_location:
                print(f"- {location}")

        next_location = input("> ")
        if not travel(next_location):
            print("Invalid location. Please try again.")

if __name__ == "__main__":
    main()
