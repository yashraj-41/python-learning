#  GUSSING NUMBER GAME
import random
n = random.randint(1,1000)
a = -1
guses = 0
while(a != n):
    a =int(input("enter you gusses no  = "))
    guses +=1

    if(a>n):
        print("lower no place")
    else:
        print("higer no place")
print(f"you have chanced the gause {guses} is corract no {n} ")