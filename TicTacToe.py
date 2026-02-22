theBoard = {'1' : ' ', '2' : ' ', '3' : ' ',
             '4' : ' ', '5' : ' ','6' : ' ',
              '7' : ' ', '8' : ' ', '9' : ' '}

boardkeys = []

for key in theBoard:
    boardkeys.append(key)

def printboard(Board):
    print(Board['1'] + '|' + Board['2'] + '|' + Board['3'])
    print('-+-+-')
    print(Board['4'] + '|' + Board['5'] + '|' + Board['6'])
    print('-+-+-')
    print(Board['7'] + '|' + Board['8'] + '|' + Board['9'])

def game():
    turn = 'X'
    count = 0

    for i in range(9):
        printboard(theBoard)
        print("It is your turn," + turn + ". Where would you like to move?")
        move = input()

        if theBoard[move] == ' ':
            theBoard[move] = turn
            count += 1
        else:
            print("This place is already filled. Choose another place.")
            continue

        if count >=5:
            if theBoard['1'] == theBoard['2'] == theBoard['3'] != ' ':
                printboard(theBoard)
                print("Game over.")
                print(turn + "won!")
                break
            elif theBoard['4'] == theBoard['5'] == theBoard['6'] != ' ':
                printboard(theBoard)
                print("Game over.")
                print(turn + "won!")
                break
            elif theBoard['7'] == theBoard['8'] == theBoard['9'] != ' ':
                printboard(theBoard)
                print("Game over.")
                print(turn + "won!")
                break
            elif theBoard['1'] == theBoard['4'] == theBoard['7'] != ' ':
                printboard(theBoard)
                print("Game over.")
                print(turn + "won!")
                break
            elif theBoard['2'] == theBoard['5'] == theBoard['8'] != ' ':
                printboard(theBoard)
                print("Game over.")
                print(turn + "won!")
                break
            elif theBoard['3'] == theBoard['6'] == theBoard['9'] != ' ':
                printboard(theBoard)
                print("Game over.")
                print(turn + "won!")
                break
            elif theBoard['3'] == theBoard['5'] == theBoard['6'] != ' ':
                printboard(theBoard)
                print("Game over.")
                print(turn + "won!")
                break
            elif theBoard['1'] == theBoard['5'] == theBoard['9'] != ' ':
                printboard(theBoard)
                print("Game over.")
                print(turn + "won!")
                break

        if count == 9:
            print("The game is over.")
            print("It is a tie!")

        if turn == 'X':
            turn = 'O'
        else:
            turn = 'X'
        
    restart = input("Do you want to play again? yes/no")
    if restart == 'yes' or restart == "Yes":
        for key in boardkeys:
            theBoard[key] = " "

        game()

if __name__ == "__main__":
    game()