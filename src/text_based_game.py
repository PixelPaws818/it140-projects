"""Project Two starter for the student's text-based adventure game."""

"""Post-Hours French Bistro Mystery text-based adventure game."""


def show_instructions():
    """Display the game objective and available commands."""
    print("Post-Hours French Bistro Mystery")
    print("Collect all 6 ingredients before facing The Rival Food Critic in the Chef's Office!")
    print("Move commands: go North, go South, go East, go West")
    print("Add to Inventory: get 'item name'")
    pass


def show_status(current_room, inventory, rooms):
    """Display the player's current game status."""
    print(f"\nYou are in the {current_room}")
    print(f"Inventory: {inventory}")
    if "item" in rooms[current_room]:
print(f"You see {rooms[current_room]['item']}")
print("----------------------")
    pass


def main():
    """Run the main gameplay loop."""
    # rooms = {
        "Main Dining Room": {
            "north": "Prep Kitchen",
            "west": "Walk-In Cooler",
            "east": "Dry Storage"
        },
        "Walk-In Cooler": {
            "north": "Pastry Station",
            "east": "Main Dining Room",
            "item": "Saffron Threads"
        },
        "Pastry Station": {
            "north": "Loading Dock",
            "south": "Walk-In Cooler",
            "east": "Prep Kitchen",
            "item": "Aged Balsamic"
        },
        "Loading Dock": {
            "south": "Pastry Station",
            "item": "Secret Recipe Book"
        },
        "Prep Kitchen": {
            "north": "Chef's Office",
            "south": "Main Dining Room",
            "west": "Pastry Station",
            "east": "Wine Cellar",
            "item": "Truffle Oil"
        },
        "Chef's Office": {
            "south": "Prep Kitchen"
        },
        "Wine Cellar": {
            "south": "Dry Storage",
            "west": "Prep Kitchen",
            "item": "Vanilla Bean"
        },
        "Dry Storage": {
            "north": "Wine Cellar",
            "west": "Main Dining Room",
            "item": "Sea Salt"
        }
}

    current_room = "Main Dining Room"

    inventory = []
    total_items_needed = 6

    show_instructions()

    while True:
    # Within the loop:
    #   - Show player status.
    show_status(current_room, inventory, rooms)
    #   - Prompt for the player's next command.
    move = input("Enter your move: ").strip()
    parts = move.split(" ", 1)
    action = parts[0].lower()
    #   - Handle valid movement commands.
    if action == "go" and len(parts) == 2:
        direction = parts[1].lower()
        if direction in rooms[current_room]:
    # - Update room/inventory state when appropriate.
    current_room = rooms[current_room][direction]
    else:
        print("You can't go that way!")
    #   - Handle valid get-item commands.
    elif action == "get" and len(parts) == 2:
        item_name = parts[1]
        if "item" in rooms[current_room] and item_name.lower() == rooms[current_room]["item"].lower():
    # - Update room/inventory state when appropriate.
    inventory.append(rooms[current_room]["item"])
    print(f"{rooms[current_room]['item']} retrieved!")
    del rooms[current_room]["item"]
else:
    print(f"Can't get {item_name}!")
    #   - Validate invalid commands.
    else:
        print("Invalid command! Use 'go <direction>' or 'get <item name>'.")
    #   - Update room/inventory state when appropriate.
    #   - Detect and display the required winning outcome.
    #   - Detect and display the required losing outcome.
    #   - End the loop when the player has won or lost.
    if current_room == "Chef's Office":
        if len(inventory) == 6:
            print("Congratulations! You collected all 6 ingredients and stopped The Rival Food Critic!")
        else:
            print("You walked into The Rival Food Critic without all 6 ingredients... GAME OVER!")
        break


if __name__ == "__main__":
main()
    pass



