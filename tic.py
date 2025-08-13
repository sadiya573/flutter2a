def initialize_board():
    return [' ' for _ in  range(9)]

    
def display_board(board):
    print("\n")
    print(f" {board[0]} | {board[1]} | {board[2]} ")
    print("---|----|---")
    print(f" {board[3]} | {board[4]} |{board[5]} ")
    print("---|----|---")
    print(f" {board[8]} | {board[7]} | {board[8]} ")
    print("\n")
def check_winner(board,player):
    win_conditions=[

        [0,1,2],[3,4,5],[6,7,8],
        [0,3,6],[1,4,7],[2,5,8],
        [0,4,8],[2,4,6]
    
    ]

    for condition in win_conditions:

        if all(board[i]==player for i in condition):
            return True
    return False
def check_draw(board):
    return''not in board
def player_move(board,player):
    while True:
        try:
            position=int(input(f"player{player},choose a position(1-9):"))-1
            if position<0 or position>8:
                print("invalid position...cchoose a position between 1 and 9")
            elif board[position]!='':
                print("position already taken..please cchoose another one")
            else:
                board[position]=player
                break
        except ValueError:
            print("invalid input.....choose a number between 1-9")
def play_game():
    print("welcome to tic tac toe!.. ")
    print("player X and player O takes turn")
    print("choose a position that will take your mark")
    print("positions on board")
    print("1|2|3")
    print("---|---|---")
    print("4|5|6")
    print("---|---|---")
    print("7|8|9")
    board=initialize_board
    current_player='X'
    while True:
        display_board(board)
        player_move(board,current_player)
        if check_winner(board,current_player):
            display_board(board)
            print(f"congrats!player{current_player}wins!...")
            break
        if check_draw(board):
            display_board(board)
            print(f"its a draw!")
            break
        current_player='O' if current_player=='X' else 'X'
play_game()