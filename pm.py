import random
from termcolor import colored

# UI & Symbol Map 
def get_symbol_map():
    ui_wall = ["......"]*4
    ui_ghost = [" .-.  ", "| OO| ", "|   | ", "'^^^' "]
    ui_hero = [" .--. ", "/ _.-'", "\\  '-.", " '--' "]
    ui_empty = ["      "]*4
    ui_pill = ["      ", " .-.  ", " '-'  ", "      "]

    wall_color = "blue"
    ghost_color = "red"
    pacman_color = "yellow"
    pill_color = "grey"

    return {
        "|": (ui_wall, wall_color),
        "-": (ui_wall, wall_color),
        "G": (ui_ghost, ghost_color),
        "@": (ui_hero, pacman_color),
        ".": (ui_empty, None),
        "P": (ui_pill, pill_color),
    }

# Initial Map 
def make_map():
    return [
        "|--------|",
        "|G..|..G.|",
        "|...PP...|",
        "|G....@|.|",
        "|...P..|.|",
        "|--------|"
    ]

# Render Board 
def render_board(game_map, final_color=None):
    symbol_map = get_symbol_map()
    for row in game_map:
        for piece in range(4):  # Each sprite has 4 lines
            for point in row:
                sprite, default_color = symbol_map.get(point, (["      "]*4, None))
                color = final_color or default_color
                if color:
                    print(colored(sprite[piece], color), end="")
                else:
                    print(sprite[piece], end="")
            print()

# Get Positions
def get_positions(game_map):
    pacman = None
    ghosts = []
    pills = []
    for r, row in enumerate(game_map):
        for c, val in enumerate(row):
            if val == "@": pacman = (r, c)
            elif val == "G": ghosts.append((r, c))
            elif val == "P": pills.append((r, c))
    return pacman, ghosts, pills

# Move Pacman 
def move_pacman(position, direction, game_map):
    r, c = position
    dr, dc = {"w": (-1, 0), "s": (1, 0), "a": (0, -1), "d": (0, 1)}.get(direction, (0, 0))
    new_r, new_c = r + dr, c + dc
    if 0 <= new_r < len(game_map) and 0 <= new_c < len(game_map[0]):
        if game_map[new_r][new_c] not in ["|", "-"]:
            return new_r, new_c
    return r, c

# Move Ghosts Randomly (No Diagonal)
def move_ghosts(ghosts, game_map):
    new_positions = []
    for r, c in ghosts:
        moves = []
        if r > 0 and game_map[r-1][c] not in ["|", "-"]:
            moves.append((r-1, c))  # up
        if r < len(game_map)-1 and game_map[r+1][c] not in ["|", "-"]:
            moves.append((r+1, c))  # down
        if c > 0 and game_map[r][c-1] not in ["|", "-"]:
            moves.append((r, c-1))  # left
        if c < len(game_map[0])-1 and game_map[r][c+1] not in ["|", "-"]:
            moves.append((r, c+1))  # right

        # Pick one move randomly, or stay if no moves
        if moves:
            new_positions.append(random.choice(moves))
        else:
            new_positions.append((r, c))
    return new_positions

# Update Map
def update_map(game_map, pacman, ghosts, pills):
    new_map = [list(row) for row in game_map]
    # Clear moving objects
    for r, row in enumerate(new_map):
        for c, val in enumerate(row):
            if val in ["@", "G", "P"]:
                new_map[r][c] = "."
    # Place pills
    for r, c in pills:
        new_map[r][c] = "P"
    # Place Pacman
    new_map[pacman[0]][pacman[1]] = "@"
    # Place ghosts
    for r, c in ghosts:
        new_map[r][c] = "G"
    return ["".join(row) for row in new_map]

# Main Game Loop 
def play_game():
    game_map = make_map()
    pacman, ghosts, pills = get_positions(game_map)

    while True:
        render_board(game_map)
        move = input("Move (WASD): ").lower()

        # Pacman moves
        pacman = move_pacman(pacman, move, game_map)
        if pacman in pills:
            pills.remove(pacman)

        # Ghosts move randomly (one step, no diagonals)
        ghosts = move_ghosts(ghosts, game_map)

        # Update map
        game_map = update_map(game_map, pacman, ghosts, pills)

        # Check collisions
        if pacman in ghosts:
            render_board(game_map, final_color="red")
            print("💀 Game Over! You were caught by a ghost!")
            break
        if not pills:
            render_board(game_map, final_color="green")
            print("🏆 You win! All pills collected!")
            break

# Start Game
if __name__ == "__main__":
    play_game()
