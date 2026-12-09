#  SANKE WATER  GUN GAME 

import random
'''
snake = 1
water = -1
gun = 0
'''
computer = random.choice([0,-1,1])
youchose = input("ENTER YOUR chosse   ")
youDir = {"s":1 , "w":-1, "g":0}
revseDir = {1:"snake",-1:"water",0:"gun"}

you = youDir[youchose]

print(f"you chose {revseDir[you]}\n computer chose {revseDir[computer]}")

if(computer == you):
    print("darw")
else:
    if(computer == 1 and you == -1):
        print("you loss")
    elif(computer == 1 and you == 0):
        print("you win")
    elif(computer == -1 and you == 1):
        print("you win")
    elif(computer == -1 and you == 0):
        print("you loss")
    elif(computer == 0 and you == 1):
        print("you loss")
    elif(computer == 0 and you == -1):
        print("you win")
    else:
        print("somithin worong ")
