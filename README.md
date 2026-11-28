# Final-project-minesweeper

A text based version of the Minesweeper game for Terminal

Final project for Systems, Algorithms and Programming 1 - course 

Group: Jamal Aghasi, Aydan Nuraddinli, Sevida Ibrahimova, Lala Abdullayeva, Ali Talishkhanov

Deadline: 30/11

## REQUIREMENTS

- Python 3,7 or later
- No imported modules except: random and time
- Every function has a docstring
- No OOP and no global variables ( constants in capital letter are  allowed )

## HOW TO RUN

    python main.py 

Run tests: 
  
    python tests.py

## HOW TO PLAY

Player types one command per turn ( not case-sensative ):

| Command | Example | Effect |
| --- | --- | --- |
| R  \<cell\> | R E5 | Reveal a cell |
| F \<cell\> | F C3 | Put or Remove a flag  |
| D | D | Debug mode (show all mines ) |
| H | H | Show the help (list of commands) |
| Q | Q | Quit the current game |

- A cell is written as a column and a row's number: C4 = column C and row 4

## SYMBOLS

| Symbol | Meaning | 
| --- | --- |
| # | Hidden cell |
| F | Flag |
| . | Revealed cell with no neighboring mines |
| 1 - 8 | Number of neighboring mines |
| * | Mine |
| W | Wrongly flagged cell |
| X | The mine that was hit |

### Difficulty levels 

| Level | Grid | Mines |
| --- | --- | --- |
| Easy | 9 x 9 | 10 |
| Medium | 12 x 12 | 25 |
| Hard | 16 x 16 | 40 |

# Rules 

- The first reveal of the cell is always safe
- If a revealed cell has 0 neighboring mines then its neighbors reveals automatically ( flood fill )
- A flagged cell cannot be revealed until a flag is removed ( flood fill does not reveal flagged cells )
- The game is won when all the cells without mine have been revealed
- Flags are not required for win
- When the game end the full board is shown: all the mines, the mine that was hit and wrongly flagged cell
- At start player can give an optional seed: the same seed and the same first move gives the same board

# Project structure 

| File | Content |
| --- | --- |
| main.py | main|
| play.py | play_game, choose_level, choose_colours |
| board.py | create_board, new_state, show_help |
| logic.py | toggle_flag, check_win, check_loss |
| neighbor.py | neighbors, count_adjacent, compute_numbers |
| input_output.py | parse_command, display_board, colour |
| core.py | place_mines, reveal |
| tests.py | tests for all functions above |

- Each member writes their own functions in their own file 

## Data structures 

- Board: a list of lists of symbols ( nested list )
- Mines: a set of tuples (row, colm)
- Game state: a dictionary state ( size, mines, revealed cells, flags, game_over and so on )
- Neighbors search: one function only ( neighbors )

# Work distribution 


| Name | Work |
| --- | --- |
| Jamal Aghasi | main.py, play.py, core.py |
| Ali Talishkhanov | neighbor.py |
| Lala Abdullayeva | input_output.py |
| Aydan Nuraddinli | board.py |
| Sevida Ibrahimova | logic.py |




