import os
import random
import time
import sys

def clear_screen():
    """Clears the terminal window."""
    # This works for Windows (nt) and Mac/Linux (posix)
    if os.name == 'nt':
        os.system('cls')
    else:
        os.system('clear')

def display_board(board):
    """Draws the game board with a guide next to it."""
    print("\n      GAME BOARD          GUIDE")
    print(f"      {board[0]} | {board[1]} | {board[2]}           1 | 2 | 3")
    print("     -----------         -----------")
    print(f"      {board[3]} | {board[4]} | {board[5]}           4 | 5 | 6")
    print("     -----------         -----------")
    print(f"      {board[6]} | {board[7]} | {board[8]}           7 | 8 | 9")
    print("\n")

def check_win(b, p):
    """Checks if player 'p' has won."""
    win_paths = [(0,1,2), (3,4,5), (6,7,8), (0,3,6), (1,4,7), (2,5,8), (0,4,8), (2,4,6)]
    return any(b[i] == b[j] == b[k] == p for i, j, k in win_paths)

def play():
    while True:
        clear_screen()
        print("================================")
        print("      TIC-TAC-TOE TERMINAL      ")
        print("================================")
        print("  1. Player vs Player")
        print("  2. Player vs Computer")
        print("  3. Exit Game")
        
        choice = input("\n  Select an option (1-3): ")

        if choice == '3':
            print("  Goodbye!")
            break
        if choice not in ['1', '2']:
            continue

        board = [" "] * 9
        turn = "X"
        is_comp = (choice == '2')

        while " " in board:
            clear_screen()
            print(f"  Mode: {'PvE' if is_comp else 'PvP'} | Current Turn: {turn}")
            display_board(board)

            if is_comp and turn == "O":
                print("  Computer is deciding...")
                time.sleep(1)
                move = random.choice([i for i, x in enumerate(board) if x == " "])
            else:
                try:
                    move_raw = input(f"  Player {turn}, enter position (1-9): ")
                    move = int(move_raw) - 1
                    if not (0 <= move <= 8) or board[move] != " ":
                        print("  Invalid spot! Try again."); time.sleep(0.8); continue
                except ValueError:
                    print("  Please enter a number."); time.sleep(0.8); continue

            board[move] = turn
            
            if check_win(board, turn):
                clear_screen()
                display_board(board)
                print(f"  🎉 PLAYER {turn} WINS! 🎉")
                input("\n  Press Enter to return to menu...")
                break
            
            turn = "O" if turn == "X" else "X"
        else:
            clear_screen()
            display_board(board)
            print("  🤝 IT'S A DRAW!")
            input("\n  Press Enter to return to menu...")

if __name__ == "__main__":
    try:
        play()
    except Exception as e:
        print(f"\n[CRITICAL ERROR]: {e}")
        input("\nPress Enter to exit...") # Keeps window open to show the error