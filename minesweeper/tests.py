'''tests.py - simple tests: one or two checks for every function.

Run from the folder that contains all the project files:
    python tests.py

Each test is a function that starts with test_ and uses assert.
"assert A == B" means: A must be equal to B, otherwise the test fails.
Only the random module is used.

Not tested here (they need a person typing with input()): choose_level,
choose_colours, play_game and main. Test them by playing the game.
'''

import random

from board import create_board, new_state, show_help
from core import place_mines, reveal
from input_output import parse_command, display_board, colours, COLOURS, RESET
from logic import toggle_flag, check_win, check_loss
from neighbor import neighbors, count_adjacent, compute_numbers

# 5 x 5 board with mines on C3 and E3:
#    A B C D E
#  1 0 0 0 0 0
#  2 0 1 1 2 1
#  3 0 1-1 2-1
#  4 0 1 1 2 1
#  5 0 0 0 0 0

MINES = {(2, 2), (2, 4)}


def make_state(rows, cols, mines):
    '''Game state with known mines, as if the first move was already done.'''
    state = new_state(rows, cols, len(mines))
    state["mines"] = set(mines)
    state["numbers"] = compute_numbers(rows, cols, state["mines"])
    state["first_move"] = False
    return state

def test_create_board():
    grid = create_board(9, 9)
    assert len(grid) == 9
    assert len(grid[0]) == 9
    assert grid[0][0] == "#"


def test_new_state():
    state = new_state(9, 9, 10)
    assert state["rows"] == 9
    assert state["cols"] == 9
    assert state["nb_mines"] == 10
    assert state["mines"] == set()
    assert state["revealed"] == set()
    assert state["flags"] == set()
    assert state["first_move"] is True
    assert state["game_over"] is False
    assert state["hit"] is None


def test_show_help_runs():
    print("--- output of show_help:")
    show_help()

def test_neighbors():
    assert len(neighbors(0, 0, 9, 9)) == 3
    assert len(neighbors(0, 4, 9, 9)) == 5
    assert len(neighbors(4, 4, 9, 9)) == 8

def test_count_adjacent():
    mines = {(0, 1), (1, 0)}
    assert count_adjacent(0, 0, 9, 9, mines) == 2
    assert count_adjacent(4, 4, 9, 9, mines) == 0


def test_compute_numbers():
    assert compute_numbers(5, 5, MINES) == [
        [0, 0, 0, 0, 0],
        [0, 1, 1, 2, 1],
        [0, 1, -1, 2, -1],
        [0, 1, 1, 2, 1],
        [0, 0, 0, 0, 0],
    ]

def test_place_mines():
    mines = place_mines(9, 9, 10, set(), (4, 4))
    assert len(mines) == 10
    assert (4, 4) not in mines


def test_first_move_is_safe():
    for seed in range(50):
        random.seed(seed)
        state = new_state(9, 9, 10)
        result = reveal((4, 4), state)
        assert result == (True, "")
        assert state["game_over"] is False
        assert (4, 4) not in state["mines"]


def test_reveal_number_cell():
    state = make_state(5, 5, MINES)
    reveal((1, 3), state)
    assert state["revealed"] == {(1, 3)}
    assert state["board"][1][3] == "2"


def test_reveal_flood_fill():
    state = make_state(5, 5, MINES)
    reveal((0, 0), state)
    assert len(state["revealed"]) == 22
    assert state["board"] == [
        [".", ".", ".", ".", "."],
        [".", "1", "1", "2", "1"],
        [".", "1", "#", "#", "#"],
        [".", "1", "1", "2", "1"],
        [".", ".", ".", ".", "."],
    ]


def test_reveal_mine():
    state = make_state(5, 5, MINES)
    reveal((2, 2), state)
    assert state["game_over"] is True
    assert state["hit"] == (2, 2)


def test_reveal_refused_cells():
    state = make_state(5, 5, MINES)
    reveal((1, 3), state)
    ok, message = reveal((1, 3), state)
    assert ok is False
    toggle_flag((0, 0), state)
    ok, message = reveal((0, 0), state)
    assert ok is False
    assert (0, 0) not in state["revealed"]

def test_toggle_flag():
    state = new_state(9, 9, 10)
    assert toggle_flag((2, 2), state) == (True, "")
    assert (2, 2) in state["flags"]
    assert state["board"][2][2] == "F"
    assert toggle_flag((2, 2), state) == (True, "")
    assert (2, 2) not in state["flags"]
    assert state["board"][2][2] == "#"


def test_toggle_flag_on_revealed_cell():
    state = make_state(5, 5, MINES)
    reveal((1, 3), state)
    ok, message = toggle_flag((1, 3), state)
    assert ok is False
    assert (1, 3) not in state["flags"]


def test_check_win():
    state = make_state(5, 5, MINES)
    assert check_win(state) is False
    for r in range(5):
        for c in range(5):
            if (r, c) not in MINES:
                reveal((r, c), state)
    assert check_win(state) is True


def test_check_loss():
    state = make_state(5, 5, MINES)
    assert check_loss(state) is False
    reveal((2, 2), state)
    assert check_loss(state) is True


def test_parse_command_valid():
    assert parse_command("R E5", 9, 9) == ("R", (4, 4), None)
    assert parse_command("f c3", 9, 9) == ("F", (2, 2), None)
    assert parse_command("D", 9, 9) == ("D", None, None)
    assert parse_command("q", 9, 9) == ("Q", None, None)


def test_parse_command_invalid():
    for text in ("R Z99", "R J1", "R 5E", "R E-5", "R", "X 1", ""):
        command, cell, error = parse_command(text, 9, 9)
        assert command is None
        assert cell is None
        assert error is not None


def test_colours():
    assert colours("3", False) == "3"
    assert colours("#", True) == "#"
    assert colours("3", True) == COLOURS["3"] + "3" + RESET


def test_display_board_runs():
    state = make_state(5, 5, MINES)
    reveal((0, 0), state)
    print("--- output of display_board (hidden, then with mines):")
    display_board(state, False, False)
    display_board(state, True, False)

def run_all():
    '''Run every test_ function and print a summary.'''
    test_create_board()
    test_new_state()
    test_show_help_runs()
    test_neighbors()
    test_count_adjacent()
    test_compute_numbers()
    test_place_mines()
    test_first_move_is_safe()
    test_reveal_number_cell()
    test_reveal_flood_fill()
    test_reveal_mine()
    test_reveal_refused_cells()
    test_toggle_flag()
    test_toggle_flag_on_revealed_cell()
    test_check_win()
    test_check_loss()
    test_parse_command_valid()
    test_colours()
    test_display_board_runs()
    print("All tests passed!")
  
if __name__ == "__main__":
    run_all()
