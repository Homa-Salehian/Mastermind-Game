
print("welcom to connect 4")

possibleletters=["0","1","2","3","4","5","6"]
gameboard=[
    [" "," "," "," "," "," "," "],
    [" "," "," "," "," "," "," "],
    [" "," "," "," "," "," "," "],
    [" "," "," "," "," "," "," "],
    [" "," "," "," "," "," "," "],
    [" "," "," "," "," "," "," "]
]
rows = 6
cols = 7

def printgameboard():#ساخت صفحه بازی
    
    for x in range (rows):
        print("   +--+--+--+--+--+--+--+") 
        print(5-x ,"|", end=" ")

        for y in range(cols):
            print(gameboard[x][y],"|" , end="")
        print()
    
    print("   +--+--+--+--+--+--+--+")
    print("    0  1  2  3  4  5  6")
    

def checkwin(markwin):
    for x in range(rows):
        for y in range(cols):

            if gameboard[x][y] == markwin:

                
                if y <= 3: # بررسی افقی
                    if (gameboard[x][y] == markwin and
                        gameboard[x][y+1] == markwin and
                        gameboard[x][y+2] == markwin and
                        gameboard[x][y+3] == markwin):
                        return True
                
                if x <= 2: # بررسی عمودی
                    if (gameboard[x][y] == markwin and
                        gameboard[x+1][y] == markwin and
                        gameboard[x+2][y] == markwin and
                        gameboard[x+3][y] == markwin):
                        return True

                if x <= 2 and y <= 3: # بررسی مورب رو به پایین
                    if (gameboard[x][y] == markwin and
                        gameboard[x+1][y+1] == markwin and
                        gameboard[x+2][y+2] == markwin and
                        gameboard[x+3][y+3] == markwin):
                        return True

                if x >= 2 and y <= 3: # بررسی مورب رو به بالا
                    if (gameboard[x][y] == markwin and
                        gameboard[x-1][y+1] == markwin and
                        gameboard[x-2][y+2] == markwin and
                        gameboard[x-3][y+3] == markwin):
                        return True
    return False

player1 = input("name(first player):")
player2 = input("name(seccond player): ")
players = [player1, player2]
mark = ["X", "O"]
turn = 0
gameover = False


while gameover == False: # شروع بازی
    printgameboard()
    print("نوبت", players[turn], "با مهره", mark[turn])

    
    while True: # گرفتن حرف ستون از بازیکن
        column = input("یک ستون از 0 تا 6 انتخاب کن: ")

        if column not in possibleletters:
            print("ورودی اشتباه. فقط 0 تا 6 وارد کن.")
        else:
            col = possibleletters.index(column)

            if gameboard[0][col] != " ":
                print("این ستون پر است. ستون دیگری انتخاب کن.")
            else:
                break


    for row in range(rows - 1, -1, -1):# قرار دادن مهره در پایین‌ترین خانه خالی
        if gameboard[row][col] == " ":
            gameboard[row][col] = mark[turn]
            break

    if checkwin(mark[turn]):
        printgameboard()
        print("تبریک", players[turn],"برنده شدی")
        gameover = True
    else:
        fullgameboard = True
        for y in range (cols):
            if gameboard[0][y] == " " :
                fullgameboard = False

        if fullgameboard :
            printgameboard()
            print("بازی مساوی شد")
            gameover = True
        else:
            if turn == 0 :
                turn = 1 
            else :
                turn = 0

