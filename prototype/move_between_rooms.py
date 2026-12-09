"""Module Six Milestone starter for the simplified movement prototype."""

# A dictionary for the simplified dragon text game.
# The dictionary links a room to other rooms.
rooms = {
    "Great Hall": {"south": "Bedroom"},
    "Bedroom": {"north": "Great Hall", "east": "Cellar"},
    "Cellar": {"west": "Bedroom"},
}


current_room = "Great Hall"

print("Welcome! Type 'go North', 'go South', 'go East', or 'go West' to move, or 'exit' to quit.")

while current_room != "exit":
# Within the loop, complete the required behavior in small steps:
#   1. Display the current room.
print("\nYou are in the", current_room)
#   2. Prompt for a movement command or "exit".
move = input("Enter your move: ").strip()
#   3. Branch for a valid move, exit, or invalid input.
if move.lower() == "exit":
    current_room = "exit"
    print("Thanks for playing!")
elif move.lower().startswith("go "):
    direction = move[3:].strip().lower()

    if direction in rooms[current_room]:
#   4. Update the room only after a valid movement command.
 current_room = rooms[current_room][direction]
    else:
        print("You can't go that way.")

    else:
        print("Invalid move. Try 'go [direction]' or 'exit'.")
#   5. Continue until the required exit condition is reached.

# AI Citation and Usage Disclosure:
# Google. (2026). Gemini (December 2026 version) [Large language model].
# Used on December 8, 2026, to help outline the while loop structure, check Python
# syntax and indentation, and verify movement and exit test cases.
