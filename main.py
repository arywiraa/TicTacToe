board = ['1', '2', '3', '4', '5', '6', '7', '8', '9']

def print_board():
    print("\n")
    print(f" {board[0]} | {board[1]} | {board[2]} ")
    print("---|---|---")
    print(f" {board[3]} | {board[4]} | {board[5]} ")
    print("---|---|---")
    print(f" {board[6]} | {board[7]} | {board[8]} ")
    print("\n")

def check_win(player):
    win_conditions = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],
        [0, 3, 6], [1, 4, 7], [2, 5, 8],
        [0, 4, 8], [2, 4, 6] 
    ]
    
    for combo in win_conditions:
        if board[combo[0]] == board[combo[1]] == board[combo[2]] == player:
            return True
    return False

def play_game():
    current_player = 'X'
    turns = 0

    while turns < 9:
        print_board()
        print(f"Giliran {current_player}!")

        try:
            choice = int(input("Pilih posisi (1-9): ")) - 1
        except ValueError:
            print("masukin angka dong, jangan huruf.")
            continue

        if 0 <= choice <= 8 and board[choice] not in ['X', 'O']:
            board[choice] = current_player
            turns += 1

            if check_win(current_player):
                print_board()
                print(f"anjayy! pemain {current_player} menang!!!")
                return

            current_player = 'O' if current_player == 'X' else 'X'
        else:
            print("posisi udah diisi atau ga valid. pilih yang lain coba")

    print_board()
    print("yahhh, seri cuyy (draw)! papan udah penuh.")

play_game()