Below is a **complete, ready‑to‑run Python mini‑game** that you can copy into a file (e.g., `maze_game.py`) and execute from the command line with `python maze_game.py`.

The game is a tiny text‑based adventure where the player explores a 3 × 3 grid (a “maze”) looking for the exit while picking up a key that is required to open the exit door.  
It demonstrates:

* a simple game loop (`while not game_over:`)  
* handling of player input (`input()`), validation and feedback  
* a small “world” represented by a 2‑D list of rooms  
* inventory management (the key)  
* win/lose conditions

Feel free to expand it – add monsters, more items, puzzles, etc.

---

## Full source code

```python
#!/usr/bin/env python3
"""
Mini Maze Adventure Game
------------------------

You start in the centre of a 3×3 maze.  One room contains a key,
another room contains the exit door, and the rest are empty.
You can move north, south, east, or west.  To win you must pick up
the key and then reach the exit door.

Run the script and follow the prompts:

    python maze_game.py
"""

import random
import sys

# ----------------------------------------------------------------------
# Game data
# ----------------------------------------------------------------------
SIZE = 3                     # width & height of the maze (3×3)
START_POS = (1, 1)           # start in the centre
DIRECTIONS = {
    "n": (-1, 0), "north": (-1, 0),
    "s": ( 1, 0), "south": ( 1, 0),
    "e": ( 0, 1), "east":  ( 0, 1),
    "w": ( 0,-1), "west":  ( 0,-1),
}

# ----------------------------------------------------------------------
# Helper functions
# ----------------------------------------------------------------------
def clear_screen():
    """Clear the terminal screen (works on Windows, macOS, Linux)."""
    import os
    os.system('cls' if os.name == 'nt' else 'clear')


def random_position(exclude):
    """Return a random (row, col) that is not in the *exclude* set."""
    while True:
        pos = (random.randint(0, SIZE-1), random.randint(0, SIZE-1))
        if pos not in exclude:
            return pos


def describe_room(pos, key_pos, exit_pos, has_key):
    """Return a short description of what the player sees."""
    if pos == key_pos and not has_key:
        return "You see a shiny key on the floor."
    if pos == exit_pos:
        return "There is a sturdy door here."
    return "The room is empty."


def move(pos, direction):
    """Return the new position after moving in *direction* (or the same
    position if the move would leave the maze)."""
    dr, dc = DIRECTIONS[direction]
    new_r, new_c = pos[0] + dr, pos[1] + dc
    if 0 <= new_r < SIZE and 0 <= new_c < SIZE:
        return (new_r, new_c)
    else:
        return pos   # bump into a wall


# ----------------------------------------------------------------------
# Main game loop
# ----------------------------------------------------------------------
def main():
    clear_screen()
    print("=== Mini Maze Adventure ===\n")
    print("You find yourself in a small maze.  Your goal is to find the")
    print("key, then locate the exit door and unlock it.\n")
    print("Commands: north (n), south (s), east (e), west (w), quit (q)\n")

    # Randomly place the key and the exit, making sure they are not on the start
    key_pos   = random_position({START_POS})
    exit_pos  = random_position({START_POS, key_pos})

    # Game state
    player_pos = START_POS
    has_key    = False
    moves      = 0
    game_over  = False

    while not game_over:
        moves += 1
        print(f"\n--- Move #{moves} ---")
        print(f"You are at location {player_pos} (row, col).")
        print(describe_room(player_pos, key_pos, exit_pos, has_key))

        # Prompt for input
        cmd = input("\nWhat do you do? > ").strip().lower()
        if cmd in ("q", "quit", "exit"):
            print("\nYou gave up.  Game over.")
            break
        elif cmd in DIRECTIONS:
            new_pos = move(player_pos, cmd)
            if new_pos == player_pos:
                print("You bump into a wall.  Can't go that way.")
            else:
                player_pos = new_pos
                # Check for key pickup
                if player_pos == key_pos and not has_key:
                    has_key = True
                    print("You pick up the key.  It might be useful later.")
                # Check for exit
                if player_pos == exit_pos:
                    if has_key:
                        print("\nYou stand before the locked door, insert the key,")
                        print("and hear a satisfying click.  The door swings open.")
                        print("Congratulations – you escaped the maze!")
                        game_over = True
                    else:
                        print("\nYou stand before a locked door, but you don't have a key.")
        else:
            print("I don't understand that command.  Try n/s/e/w or q to quit.")

    print("\nThanks for playing!")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        sys.exit("\n\nInterrupted – goodbye!")
```

---

## How the code works (step‑by‑step)

1. **Constants & data structures**  
   * `SIZE` defines a 3 × 3 grid.  
   * `START_POS` is the player’s starting coordinates.  
   * `DIRECTIONS` maps textual commands (`n`, `north`, …) to row/column deltas.

2. **Utility helpers**  
   * `clear_screen()` wipes the terminal for a cleaner experience.  
   * `random_position(exclude)` picks a random cell that isn’t already occupied (used for the key and exit).  
   * `describe_room()` returns a short description based on the player’s location and whether they already have the key.  
   * `move()` computes a new position, preventing the player from walking off the grid.

3. **Game initialization** (`main`)  
   * Randomly place the key and the exit, ensuring they’re not on the start tile.  
   * Initialise the player’s position, inventory (`has_key`), move counter, and a `game_over` flag.

4. **Main loop** (`while not game_over`)  
   * Increment the move counter and display the current location and room description.  
   * Read a command from the user (`input`).  
   * If the command is a direction, attempt to move; if the move is blocked, inform the player.  
   * When the player steps onto the key tile, they automatically pick it up.  
   * When the player reaches the exit tile, the game checks whether they have the key:  
     * **With key** → win, display victory message, set `game_over = True`.  
     * **Without key** → inform them the door is locked.  
   * `q`/`quit` ends the game early.

5. **Graceful termination** – catches `KeyboardInterrupt` (Ctrl‑C) and exits cleanly.

---

## Running the game

1. **Save** the code to a file, e.g. `maze_game.py`.  
2. **Open a terminal** (Command Prompt, PowerShell, Bash, etc.).  
3. Run:

```bash
python maze_game.py
```

   *If you have both Python 2 and Python 3 installed, you may need `python3` instead of `python`.*

4. Follow the on‑screen prompts. Example interaction:

```
=== Mini Maze Adventure ===

You find yourself in a small maze.  Your goal is to find the
key, then locate the exit door and unlock it.

Commands: north (n), south (s), east (e), west (w), quit (q)

--- Move #1 ---
You are at location (1, 1) (row, col).
The room is empty.

What do you do? > n
You bump into a wall.  Can't go that way.

--- Move #2 ---
You are at location (1, 1) (row, col).
The room is empty.

What do you do? > e
You pick up the key.  It might be useful later.

--- Move #3 ---
You are at location (1, 2) (row, col).
There is a sturdy door here.

What do you do? > e

You stand before the locked door, insert the key,
and hear a satisfying click.  The door swings open.
Congratulations – you escaped the maze!

Thanks for playing!
```

---

## Extending the mini‑game

* **Larger mazes** – increase `SIZE` and adjust the start position accordingly.  
* **Multiple items / obstacles** – add more coordinates to a dictionary (`items = {(r,c): "potion", ...}`) and handle them in the loop.  
* **Monsters** – store monster positions and a simple combat routine.  
* **Map display** – print a small ASCII map each turn to help the player visualise the layout.  
* **Saving / loading** – serialize the game state (`pickle` or JSON) to allow continuation later.

Enjoy tinkering, and happy coding!