"""Module Six Milestone starter for the simplified movement prototype."""

# A dictionary for the simplified dragon text game.
# The dictionary links a room to other rooms.
rooms = {
    "Great Hall": {"south": "Bedroom"},
    "Bedroom": {"north": "Great Hall", "east": "Cellar"},
    "Cellar": {"west": "Bedroom"},
}


current_room = "Great Hall"    

print("Move commands: go North, go South, go East, go West")
print("Type 'exit' to quit the game.")

while current_room != "exit":
    # Within the loop, complete the required behavior in small steps:
    # 1. Display the current room.
    print("\nYou are currently in the", current_room)

    # 2. Prompt for a movement command or "exit".
    command = input("Enter your command: ").strip()
    parts = command.split()

    # 3. Branch for a valid move, exit, or invalid input.
    if command.lower() == "exit":
        current_room = "exit"
        print("Exiting the game. Goodbye!")

    elif len(parts) == 2 and parts[0].lower() == "go":
        direction = parts[1].lower()

        if direction in rooms[current_room]:
            # 4. Update the room only after a valid movement command.
            current_room = rooms[current_room][direction]
        else:
            print("You cannot go that way.")

else:
    print("Invalid command. Please enter 'go [Direction]' or 'exit'.")

# Tested: go South, go North (blocked), asdf (invalid command), and exit.
# Within the loop, complete the required behavior in small steps:
#   1. Display the current room.
#   2. Prompt for a movement command or "exit".
#   3. Branch for a valid move, exit, or invalid input.
#   4. Update the room only after a valid movement command.
#   5. Continue until the required exit condition is reached.


