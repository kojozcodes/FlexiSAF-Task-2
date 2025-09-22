import random

# Define the game board
board = [" " for _ in range(9)]


def print_board():
    print()
    for i in range(3):
        print(" | ".join(board[i*3:(i+1)*3]))
        if i < 2:
            print("---------")
    print()


# Check if a player has won
def check_win(player):
    win_conditions = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],   # rows
        [0, 3, 6], [1, 4, 7], [2, 5, 8],   # columns
        [0, 4, 8], [2, 4, 6]               # diagonals
    ]
    for cond in win_conditions:
        if board[cond[0]] == board[cond[1]] == board[cond[2]] == player:
            return True
    return False


# Check if the game is a tie
def check_tie():
    return " " not in board


# Player move
def player_move():
    while True:
        try:
            move = int(input("Enter your move (1-9): ")) - 1
            if 0 <= move < 9 and board[move] == " ":
                board[move] = "X"
                break
            else:
                print("Invalid move. Try again.")
        except ValueError:
            print("Please enter a number between 1 and 9.")


# AI move (random strategy)
def ai_move():
    available_moves = [i for i in range(9) if board[i] == " "]
    move = random.choice(available_moves)
    board[move] = "O"
    print(f"Computer chooses position {move+1}")


# Main game loop
def play_game():
    global board
    board = [" " for _ in range(9)]  # reset the board each new game
    print("Welcome to Tic-Tac-Toe!")
    print_board()

    while True:
        player_move()
        print_board()
        if check_win("X"):
            print("You win!")
            break
        if check_tie():
            print("It's a tie!")
            break

        ai_move()
        print_board()
        if check_win("O"):
            print("Computer wins!")
            break
        if check_tie():
            print("It's a tie!")
            break

    # Ask if user wants to play again (recursion)
    again = input("Would you like to play again? (y/n): ").lower()
    if again == "y":
        play_game()  # recursive call
    else:
        print("Thanks for playing! Goodbye")


# Call the main game loop
play_game()
