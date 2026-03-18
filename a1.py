# DO NOT modify or add any import statements
from support import *

# Name: Jiating, Chi
# Student Number: 49818893
# Favorite Tree: Eucalyptus
# -----------------------------------------------------------------------------

# Define your classes and functions here

def num_hours() -> float:
    """
Description: Return the number of hours (as a float) spent working on the assignment.
             This function is mainly used for data collection and to verify that the
             submission system (Gradescope) works correctly. The returned value is not
             graded for correctness.
             
Returns: float, the estimated number of hours spent on the assignment.
    """
    hours = 40.8
    return hours

def get_size(piece: Piece) -> int:
    """
Description: Return the size of the specified piece as an integer. Pieces are
             represented in one of two formats:  "/X\\" for Cups
                                                 "(X)" for Mugs
             where X is the size of the piece. Sizes are always whole integers.
             
Parameters: piece (Piece): The piece string whose size is to be extracted.
            Must exactly match one of the valid formats.

Returns: int, The integer size of the piece.
    """
    return int(piece[1:-1])  #slicing: /3\ index: 0, 1, 2
                             #piece[1:-1] means index 1 to last index(not incuded)


def generate_initial_pieces(num_pieces: int) -> tuple[list[Cup], list[Mug]]:
    """
Description: Generate the initial sets of pieces for both players. The first element
             of the returned tuple contains Cup pieces, and the second element contains
             Mug pieces. Each player receives pieces labeled from size 1 up to the
             specified number.

Parameters: num_pieces (int), the number of pieces to generate for each player.
            Must be non-negative.

Returns: tuple[list[Cup], list[Mug]]: A tuple containing two lists:
         - The first list contains Cup pieces ("/X\\").
         - The second list contains Mug pieces ("(X)").
         Each list has exactly num_pieces elements.


    """
    cups = [] #create a new list for cup
    mugs = [] #create a new list for mug
    for total_pieces in range(1, num_pieces + 1):  #ex: input 6, size from 1 to 6
        cups.append(f"/{total_pieces}\\")
        mugs.append(f"({total_pieces})")
    return (cups, mugs)



def get_piece(pieces: list[Piece], desired_size: int) -> Piece | None:
    """
Description: Return the first occurrence of a piece with the specified size from the
             given list. If no such piece exists in the list, return None.

Parameters: pieces (list[Piece]): A list of pieces, each correctly formatted.
            desired_size (int): The size of the piece to search for.

Returns: Piece | None: The first piece that matches the desired size,
         or None if no matching piece exists.
    """
    for sizes in pieces:
        if get_size(sizes) == desired_size:
             return sizes
    return None


def generate_initial_board(board_size: int) -> Board:
    """
Description: Generate an empty square board with the specified number of rows and columns.
             The board is represented as a list of lists, where each inner list represents
             a row of the board. Each position is initialized to None, representing an
             empty space.
             
Parameters: board_size (int), the number of rows and columns of the square board.
            Must be non-negative.

Returns: Board: A square 2D list of size board_size x board_size, where every
         element is None.
    """
    board = []
    for x in range(1, board_size + 1): #from range one to board_size + 1
        x = [None]
        board.append((x) * board_size) #create the rows and columns
        
    return board



def can_place(board: Board, column: int, piece: Piece) -> bool:
    """
Description: check if a piece can be legally placed in a given column of the board.
             A piece must fall to the lowest available cell in the column,
             and it may only rest on top of a smaller piece. A piece cannot be places on a piece
             of equal or larger size, and cannot be placed if the column is full.
             
Parameters: board (Board): The current game board represented as a 2D list.
            column (int): The zero-based index of the column into which the piece is to be dropped.
            piece (Piece): The piece to drop, correctly formatted withstrictly positive size.

Returns: bool, True if the piece can be placed according to the rules,
         False otherwise

    """
    top = board[0][column]  #first cell of each column
    if top is None:  #can place when None
        return True
    if get_size(top) < get_size(piece):  #if the piece in first cell < the piece, can place
        return True
    return False



def drop_piece(board: Board, column: int, piece: Piece) -> None:
    """
Description: Drop the specified piece into the given column of the board following
             the gameplay rules. The piece falls to the lowest available cell in
             the column. If the piece covers smaller pieces, those covered positions
             are cleared (set to None) unless the new piece itself occupies that cell.
             The move is assumed to be legal (ex, can_place would return True).
             Columns are zero-indexed (0 refers to the leftmost column).

Parameters: board (Board): The current game board represented as a 2D list of rows.
            column (int): The zero-based index of the column into which the piece is dropped.
            piece (Piece): The piece to drop, correctly formatted with strictly positive size.

Returns: None

    """
    rows = len(board)
    new_size = get_size(piece)

    blocker_row = None   #the first piece that blocks the falling piece
    crushed_rows = []   #rows that are crushed by piece

    for r in range(rows):
        cell = board[r][column]
        if cell is not None:  #only compare if the cell is not empty
            size_cell = get_size(cell)

            if size_cell < new_size:
                crushed_rows.append(r)  #mark the smaller piece to be crushed
            else:
                blocker_row = r  #mark the get_size(cell) is bigger or equal
                break

    for r in crushed_rows:
        board[r][column] = None  #remove all smaller pieces 

    if blocker_row is None:  #no one stop the piece
        start = rows - 1
    else:
        start = blocker_row - 1  #stop at the blocker_row - 1

    landing = None  #search for the first empty cell to place the new piece
    for r in range(start, -1, -1):
        if board[r][column] is None:
            landing = r
            break

    board[landing][column] = piece #place the new piece at landing
    return None


def display_board(board: list[list[str]]):
    """
Description: Print the current state of the game board in a formatted, grid-like
             layout. Each row of the board is displayed with borders and spacing,
             and the column numbers are shown at the bottom. Gradescope requires
             the printed output to match exactly, including whitespace and alignment.
             The function does not return a value.

Parameters: board (list[list[str]]): The game board represented as a 2D list.
            Each cell is either None (for empty) or a string of length 3
            (representing a piece).

Returns: None
    """
    rows = len(board)  #get the total number of rows
    columns = len(board[0])  #get the total number of columns

    line = "  " + ("+-----")* columns + "+"
    print(line)  #the horizontal line

    for r in range(rows):
       if r + 1 < 10:  #r start from 0 and not more than 9
           row_num = str(r + 1) + " "  #r start from 0
           
       for c in range(columns):
            cell = board[r][c]
            if cell is None:
                cell_text = "     "  #display as blank space
            else:
                cell_text = " " + cell + " "
            row_num = row_num + "|" + cell_text
       row_num += "|"
       print(row_num)
       print(line)

    bottom = "     "  #the bottom line
    for i in range(1, columns + 1):
        num = str(i)
        space = "     "
        bottom = bottom + num + space
    print(bottom.rstrip())



def get_game_settings() -> tuple[int, int]:
    """
Description: Prompt the user to enter the game settings: the number of pieces per
             player and the board size. Both values must be integers between 4 and 9
             inclusive. The function will repeatedly prompt the user until valid inputs
             are provided. Invalid inputs trigger the INVALID_GAME_SETTING_MESSAGE,
             after which the user is reprompted. The prompts are given by the constants
             PIECE_NUM_PROMPT and BOARD_SIZE_PROMPT.

Parameters: None

Returns: tuple[int, int]: A tuple containing two integers:
         - The number of pieces for each player.
         - The number of columns (and rows) for the board.
    """
    while True:
        player = input("Enter the number of pieces for each player: ")
        if len(player) == 1 and player in "456789":
            player = int(player)
            break
        print(INVALID_GAME_SETTING_MESSAGE)
            
    while True:
        size = input("Enter the board size: ")
        if len(size) == 1 and size in "456789":
            size = int(size)
            break
        print(INVALID_GAME_SETTING_MESSAGE)
        
    return (player, size)




def get_player_command(board: Board, available_piece: list[Piece]) -> str:
    """
Description: Repeatedly prompt the player until a valid command is entered. Valid
             commands (case-insensitive, returned in lower case) are:
             - "help"
             - "quit"
             - "drop <col> <size>" where <col> is 1-indexed and <size> matches
             an available piece. Invalid input prints an error message and
             re-prompts. No gameplay actions are performed here.
             
Parameters: board (Board): The current game board used to validate column bounds
             and legality.
             available_pieces (list[Piece]): Pieces the player can use.

Returns: str: The first valid command ("help", "quit", or "drop <col> <size>").


    """
    cols = len(board[0])
    sizes = [get_size(p) for p in available_piece]  #get size from the available_piece

    while True:
        print(COMMAND_PROMPT, end="")  #print the command without cahnging the line
        raw = input()  # put command in row
        lower = raw.lower()  #change it into thr lower case

        
        if lower == "help":
            return "help"
        if lower == "quit":
            return "quit"

        if not lower.startswith("drop "):  #starts with drop and with one space as the separator
            print(INVALID_FORMAT_MESSAGE)
            continue

        parts = raw.split(" ")  # use " " to seperate the raw
        if len(parts) != 3:  #exclusive (Drop 1 1 1)
            print(INVALID_FORMAT_MESSAGE)
            continue

        _, col_str, size_str = parts

        
        if not (col_str.isdigit() and size_str.isdigit()):  #exclusive negative, float number
            print(INVALID_INTEGERS_MESSAGE)
            continue

        col = int(col_str)
        size = int(size_str)

        
        if not (1 <= col <= cols):  #check the players input col num is in the valid range
            print(INVALID_COLUMN_MESSAGE)
            continue

       
        if size not in sizes:  #check the size 
            print(INVALID_SIZE_MESSAGE)
            continue

        
        col0 = col - 1  #change human base into 0-base
        legal = False
        for p in available_piece:
            if get_size(p) == size and can_place(board, col0, p):  #have the piece in the same size and can place
                legal = True
                break  #exit the loop
            
        if not legal:  #after checking all pieces, if no legal move was found
            print(ILLEGAL_MOVE_MESSAGE)
            continue

        return f"drop {col} {size}"



from support import CUPS, MUGS
def check_win(board: Board) -> str | None:
    """
Description: Determine if either player has won given the current board. Return CUPS
             if Cups have an unbroken line (length ≥ 3), MUGS if Mugs have one, or
             None if no player has won. At most one such line exists.

Parameters: board (Board): The current game board (2D list) with cells as None or
            correctly formatted pieces.

Returns: str | None: CUPS, MUGS, or None.

    """
    rows = len(board)
    cols = len(board[0])
    check = 3  #if lengh >= 3, win, so only check lengh = 3

    for r in range(rows):
        for c in range(cols):
            cell = board[r][c]
            if cell is None:
                continue

            if cell[0] == "/":
                me = CUPS
            else:
                me = MUGS

            #the horizontal line
            # if lenght 3, 3-1 = 2, check 2 more
            if c + (check -1) < cols:
                ok = True
                k = 1
                while k < check:
                    nxt = board[r][c + k]
                    if nxt is None:
                        ok = False
                        break
                    if nxt[0] == "/":
                        ID = CUPS
                    else:
                        ID = MUGS
                    if ID != me:
                        ok = False
                        break
                    k += 1
                if ok:
                    return me
                        
                
            #the vertical line
            if r + (check - 1) < rows:
                ok = True
                k = 1
                while k < check:
                    nxt = board[r + k][c]
                    if nxt is None:
                        ok = False
                        break
                    if nxt[0] == "/":
                        ID = CUPS
                    else:
                        ID = MUGS
                    if ID != me:
                        ok = False
                        break
                    k += 1
                if ok:
                    return me
                
            #diagonal down-right
            if r + (check - 1) < rows and c + (check - 1) < cols:
                ok = True
                k = 1
                while k < check:
                    nxt = board[r + k][c + k]
                    if nxt is None:
                        ok = False
                        break
                    if nxt[0] ==  "/":
                        ID = CUPS
                    else:
                        ID = MUGS
                    if ID != me:
                        ok = False
                        break
                    k += 1
                if ok:
                    return me

            #diagonal up-right
            if r - (check -1) >= 0 and c + (check - 1) < cols:  #r - (check - 1) >= 0 → cannot go above the top row
                ok = True
                while k < check:
                    nxt = board[r - k][c + k]
                    if nxt is None:
                        ok = False
                        break
                    if nxt[0] == "/":
                        ID = CUPS
                    else:
                        ID = MUGS
                    if ID != me:
                        ok = False
                        break
                    k += 1
                if ok:
                    return me
                        
    return None

from support import(
    HELP_COMMAND, QUIT_COMMAND, DROP_COMMAND,
    CUPS, MUGS,
    WELCOME_MESSAGE, COMMAND_PROMPT,
    MOVE_MESSAGE, PIECES_MESSAGE,
    INVALID_MOVE_MESSAGE, INVALID_FORMAT_MESSAGE, INVALID_INTEGERS_MESSAGE,
    INVALID_COLUMN_MESSAGE, INVALID_SIZE_MESSAGE, ILLEGAL_MOVE_MESSAGE,
    PIECE_NUM_PROMPT, BOARD_SIZE_PROMPT, INVALID_GAME_SETTING_MESSAGE,
    HELP_MESSAGE,
    GAME_OVER_MESSAGE, WIN_MESSAGE, DRAW_MESSAGE,
    REPLAY_PROMPT
    )




def play_game():
    """
Description: Coordinate one full game of Mug Drop (per the Gameplay spec, excluding
             steps 8 and 9). Orchestrates: reading settings, initializing state,
             alternating turns, displaying the board, prompting for commands,
             validating input, applying moves, and announcing win/draw results.
             All printed text (including prompts) must exactly match the constants
             provided in support.py and the Gradescope expectations. Per the spec,
             there is no blank line between the final board display and the draw
             message.

Parameters/Args: None

Returns: None
    """
    
    print(WELCOME_MESSAGE)

    # Read number of pieces per player (4..9)
    while True:
        raw = input(PIECE_NUM_PROMPT).strip()
        if raw.isdigit():
            rows = int(raw)
            if 4 <= rows <= 9:
                break
        print(INVALID_GAME_SETTING_MESSAGE)

    # Read board width (4..9)
    while True:
        raw = input(BOARD_SIZE_PROMPT)
        if raw.isdigit():
            cols = int(raw)
            if 4 <= cols <= 9:
                break
        print(INVALID_GAME_SETTING_MESSAGE)

    # max_size = min(rows, cols) without using min() or ternary
    if rows < cols:
        max_size = rows
    else:
        max_size = cols

    board = generate_initial_board(cols)        # exactly one argument
    players = generate_initial_pieces(rows) # players[0]=Cups, players[1]=Mugs
    current_player = 0

    # Only render at start of a turn or after help or successful move.
    need_render = True

    while True:
        if need_render:
            display_board(board)
            print()
            if current_player == 0:
                print("Cups to move.")
            else:
                print("Mugs to move.")

            # Build "Available to place: ..." inline (no nested def, no comprehensions)
            available_piece = players[current_player]
            sizes = []
            i = 0
            while i < len(available_piece):
                s = get_size(available_piece[i])
                sizes.append(s)
                i += 1
            # selection sort ascending
            i = 0
            while i < len(sizes):
                m = i
                j = i + 1
                while j < len(sizes):
                    if sizes[j] < sizes[m]:
                        m = j
                    j += 1
                tmp = sizes[i]
                sizes[i] = sizes[m]
                sizes[m] = tmp
                i += 1
            # render tokens
            rendered = []
            i = 0
            sizes = []
            i = 0
            while i < len(players[current_player]):
                s = get_size(players[current_player][i])
                available_piece = players[current_player]
                sizes.append(s)
                i += 1
            # selection sort ascending
            i = 0
            while i < len(sizes):
                m = i
                j = i + 1
                while j < len(sizes):
                    if sizes[j] < sizes[m]:
                        m = j
                    j += 1
                tmp = sizes[i]
                sizes[i] = sizes[m]
                sizes[m] = tmp
                i += 1
            # render tokens
            rendered = []
            i = 0
            if current_player == 0:
                while i < len(sizes):
                    rendered.append("/" + str(sizes[i]) + "\\")
                    i += 1
            else:
                while i < len(sizes):
                    rendered.append("(" + str(sizes[i]) + ")")
                    i += 1
            # join with ", "
            available_line = "Available to place: "
            i = 0
            while i < len(rendered):
                available_line += rendered[i]
                if i + 1 < len(rendered):
                    available_line += ", "
                i += 1
            print(available_line)

        cmd = get_player_command(board, available_piece)

        if cmd == "help":
            print(HELP_MESSAGE)
            need_render = True
            continue

        if cmd == "quit":
            return  # no "Game over" on quit

        parts = cmd.split()
        if len(parts) != 3 or parts[0] != "drop":
            print(INVALID_FORMAT_MESSAGE)
            need_render = False
            continue

        col_str = parts[1]
        size_str = parts[2]
        if not (col_str.isdigit() and size_str.isdigit()):
            print(INVALID_INTEGERS_MESSAGE)
            need_render = False
            continue

        col = int(col_str)
        size = int(size_str)
        if not (1 <= col <= cols):
            print(INVALID_COLUMN_MESSAGE)
            need_render = False
            continue

        # Check ownership of piece size and cap by max_size
        has_size = False
        i = 0
        while i < len(players[current_player]):
            if get_size(players[current_player][i]) == size:
                has_size = True
                break
            i += 1
        if  not has_size:
            print("Invalid piece size. Please try again.")
            need_render = False
            continue

        col0 = col - 1

        # Find a legal piece of that size for that column
        chosen_index = -1
        i = 0
        while i < len(players[current_player]):
            p = players[current_player][i]
            if get_size(p) == size and can_place(board, col0, p):
                chosen_index = i
                break
            i += 1

        if chosen_index == -1:
            print(ILLEGAL_MOVE_MESSAGE)
            need_render = False
            continue

        # Apply move
        piece_to_drop = players[current_player][chosen_index]
        drop_piece(board, col0, piece_to_drop)
        # remove by index (avoid list.remove)
        del players[current_player][chosen_index]

        # Check win
        if check_win(board):
            display_board(board)
            print()  # blank line before Game over
            if current_player == 0:
                print("Game over, Cups Win!")
            else:
                print("Game over, Mugs Win!")
            return

        # Check draw (no pieces left at all)
        if len(players[0]) == 0 and len(players[1]) == 0:
            display_board(board)
            print("Game over, it is a draw!")
            return
        
         # Next turn
        current_player = 1 - current_player
        need_render = True


        
def main():
    """
Description: Run the Mug Drop program loop. Repeatedly executes a full game via
             play_game(), then prompts the user with REPLAY_PROMPT to decide whether
             to play again. Continues only if the response is 'y' (case-insensitive).
             This function corresponds to Gameplay steps 8 and 9 and is invoked only
             when the module is run as a script (via the __main__ guard).

Parameters/Args: None

Returns: None
    """
    while True:
        play_game()  #playone game
        ans = input(REPLAY_PROMPT)
        if ans.lower() != "y":
            break     # if not y, exit the game

if __name__ == "__main__":
    main()

