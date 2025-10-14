from math import inf

def printboard(board):
    for row in board:
        print("|".join(row))
    print()

def checkwinner(board):
    for row in board:
        if row[0]==row[1]==row[2] and row[0]!=" ":
            return row[0]
    for col in range(3):
        if board[0][col]==board[1][col]==board[2][col] and board[0][col]!=" ":
            return board[0][col]
    
    if board[0][0]==board[1][1]==board[2][2] and board[0][0]!=" ":
        return board[0][0]
    
    if board[2][0]==board[1][1]==board[0][2] and board[2][0]!=" ":
        return board[2][0]
    return None

def ismovesleft(board):
    for row in board:
        if " " in row:
            return True
    return False


def minimax(depth,board,maximizing):
    winner=checkwinner(board)
    if winner=="X":
        return -10
    elif winner=="O":
        return 10
    elif not ismovesleft(board):
        return 0

    if maximizing:
        best=-inf
        for i in range(3):
            for j in range(3):
                if board[i][j]==" ":
                    board[i][j]="O"
                    score=minimax(depth+1,board,False)
                    board[i][j]=" "
                    best=max(score,best)
        return best
    else:
        best=inf
        for i in range(3):
            for j in range(3):
                if board[i][j]==" ":
                    board[i][j]="X"
                    score=minimax(depth+1,board,True)
                    board[i][j]=" "
                    best=min(score,best)
        return best

def aibestmove(board):
    best=-inf
    bestmove=(-1,-1)
    for i in range(3):
        for j in range(3):
            if board[i][j]==" ":
                board[i][j]="O"
                score=minimax(0,board,False)
                board[i][j]=" "
                if score>best:
                    best=score
                    bestmove=(i,j)
    return bestmove

def playgame():
    print("you are X and your opponent AI is O")
    print("Make your first move")
    board=[[" " for _ in range(3)] for _ in range(3)]
    printboard(board)
    while True:
        while True:
            try:
                x,y=map(int,input("Enter your move(X Y):").split())
                if board[x][y]==" ":
                    board[x][y]="X"
                    break
                else:
                    print("Enter the box coordinates which are not filled")
            except:
                print("The coordinates mmust be between 0 and 3!!!")
        
        printboard(board)

        if checkwinner=="X":
            print("You win!")
            break
        
        if not ismovesleft(board):
            print("its a draw")
            break
        
        print("Ai's move.\n Ai is thinking...")
        move=aibestmove(board)
        board[move[0]][move[1]]="O"

        printboard(board)

        if checkwinner(board)=="O":
            print("Ai wins")
            break
        if not ismovesleft(board):
            print("It's a draw!")
            break
playgame()