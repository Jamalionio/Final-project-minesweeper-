'''logic.py - flags and end-of-game checks.

Owner: Sevida Ibrahimova
'''

FLAG = "F"
HIDDEN = "#"


def toggle_flag(cell, state):
    '''Put a flag on a hidden cell, or remove it if there is one.

    Must update state["flags"] and state["board"] ('F' or '#').
    A revealed cell cannot be flagged.

    Parameters:
        cell (tuple): (row, col)
        state (dict): game state

    Returns:
        tuple: (ok, message). (True, "") if done,
               (False, "text of the error") if the cell is revealed.
    '''
    if cell in state["revealed"]:
        return False, "Cell is already revealed."

    row, col = cell
    if cell in state["flags"]:
        state["flags"].remove(cell)
        state["board"][row][col] = HIDDEN
    else:
        state["flags"].add(cell)
        state["board"][row][col] = FLAG

    return True, ""


def check_win(state):
    '''Check if the player won: all cells without a mine are revealed.

    Parameters:
        state (dict): game state

    Returns:
        bool: True if the game is won
    '''
    safe_cells = state["rows"] * state["cols"] - state["nb_mines"]
    return len(state["revealed"]) == safe_cells and not state["game_over"]


def check_loss(state):
    '''Check if the player lost (a mine was revealed).

    Parameters:
        state (dict): game state

    Returns:
        bool: True if the game is lost
    '''
    return state["game_over"]
