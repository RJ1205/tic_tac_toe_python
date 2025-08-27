grid: list[list[str]] = []


def init_grid() -> None:
    """Initializes an empty 3x3 grid"""
    global grid
    grid = [[" "] * 3 for _ in range(3)]


def print_grid() -> None:
    """Prints the grid"""
    print("---------")
    for row in grid:
        print(f"| {' '.join(row)} |")
    print("---------")


def make_move(player: str) -> None:
    """Prompt until the user makes a valid move"""
    while True:
        coords = input().split()

        # check numbers
        if not all(coord.isdigit() for coord in coords):
            print("You should enter numbers!")
            continue

        if len(coords) != 2:
            print("You should enter two numbers!")
            continue

        r, c = map(int, coords)

        if r not in [1, 2, 3] or c not in [1, 2, 3]:
            print("Coordinates should be from 1 to 3!")
            continue

        if grid[r - 1][c - 1] != " ":
            print("This cell is occupied! Choose another one!")
            continue

        # valid move
        grid[r - 1][c - 1] = player
        break


def check_game_state() -> str:
    """Checks current game state"""
    wins = [
        # rows
        [(0, 0), (0, 1), (0, 2)],
        [(1, 0), (1, 1), (1, 2)],
        [(2, 0), (2, 1), (2, 2)],
        # cols
        [(0, 0), (1, 0), (2, 0)],
        [(0, 1), (1, 1), (2, 1)],
        [(0, 2), (1, 2), (2, 2)],
        # diagonals
        [(0, 0), (1, 1), (2, 2)],
        [(0, 2), (1, 1), (2, 0)],
    ]

    x_wins = any(all(grid[r][c] == "X" for r, c in line) for line in wins)
    o_wins = any(all(grid[r][c] == "O" for r, c in line) for line in wins)

    all_cells = sum(grid, [])
    if x_wins:
        return "X wins"
    elif o_wins:
        return "O wins"
    elif " " not in all_cells:
        return "Draw"
    else:
        return "Game not finished"


def main() -> None:
    init_grid()
    print_grid()


    game_state = "Game not finished"
    player = "X"

    while game_state == "Game not finished":
        make_move(player)
        print_grid()
        game_state = check_game_state()

        player = "O" if player == "X" else "X"

    print(game_state)


if __name__ == "__main__":
    main()
