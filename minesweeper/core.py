'''core.py - mine placement and reveal with flood fill.

Owner: Jamal Aghasi 
'''

import random

from neighbor import neighbors, compute_numbers


def place_mines(rows, cols, nb_mines, safe_zone, safe_cell):
    '''Randomly place the mines, never on safe_cell.

    Parameters:
        rows, cols (int): board size
        nb_mines (int): number of mines to place
        safe_zone (set): set of (row, col) of safe cell's neigbors
        safe_cell (tuple): (row, col) of the first revealed cell

    Returns:
        set: set of tuples (row, col) containing the mines
    '''
    
    mines = set()
    while len(mines) < nb_mines:
        mine = (random.randint(0, rows - 1), random.randint(0, cols - 1))
        if mine in safe_zone or mine == safe_cell or mine in mines:
                continue
        mines.add(mine)

    return mines

def reveal(cell, state):
    '''Reveal a cell. If it has 0 neighbouring mines, flood fill.

    Uses a while loop and a list as a stack. Flagged cells are not opened.
    On the first move: place_mines + compute_numbers, then first_move = False.
    If the cell is a mine: state["game_over"] = True, state["hit"] = cell.
    Updates state["revealed"] and state["board"].

    Parameters:
        cell (tuple): (row, col)
        state (dict): game state

    Returns:
        tuple:(False, "text") if the cell is already revealed or flagged, otherwise (True, "")
    '''

    if cell in state["revealed"]:
        return (False, "You cannot open revealed cell, choose another one!")
        
    if cell in state["flags"]:
        return (False, "You cannot open the flagged cell, remove flag from there or choose another cell!")
        
    if cell in state["mines"]:
        state["hit"] = cell 
        state["game_over"] = True
        return (True, "")
        
    if state["first_move"]:
        safe_zone = neighbors(cell[0], cell[1], state["rows"], state["cols"])
        state["mines"] = place_mines(state["rows"], state["cols"], state["nb_mines"], safe_zone, cell)
        state["numbers"] = compute_numbers(state["rows"], state["cols"], state["mines"])
        state["first_move"] = False
        
    stack = [cell]
    while stack:
        row, colm = stack.pop()
        if (row, colm) in state["flags"] or (row, colm) in state["revealed"]:
            continue
        num = state["numbers"][row][colm]
        state["revealed"].add((row, colm))
        if num == 0:
            state["board"][row][colm] = "."
            for c in neighbors(row, colm, state["rows"], state["cols"]):
                if c not in state["revealed"] and c not in state["flags"]:
                    stack.append(c)
        else:
            state["board"][row][colm] = str(num)

    return (True, "")
            
        
        
        
