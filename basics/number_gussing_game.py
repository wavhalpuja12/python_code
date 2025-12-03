'''winning_number = 56
guss = 1
number = int(input("Enter gussing number between 1 to 100:"))
game_over = False
while not game_over:
    if(number==winning_number):
        print(f"you won,your gussing number{guss}times")
        game_over = True
    else:
        if(number<winning_number):
            print("to low")
            guss=guss+1
            number=int(input("guess again:"))
        else:
            if(number>winning_number):
                print("to high")
                guss=guss+1
                number=int(input("guess again:"))'''
                

import random
winning_number = random.randint(1,100)
guss = 1
number = int(input("Enter gussing number between 1 to 100:"))
game_over = False
while not game_over:
    if(number==winning_number):
        print(f"you won,your gussing number{guss}times")
        game_over = True
    else:
        if(number<winning_number):
            print("to low")
            guss=guss+1
            number=int(input("guess again:"))
        else:
            if(number>winning_number):
                print("to high")
                guss=guss+1
                number=int(input("guess again:"))

