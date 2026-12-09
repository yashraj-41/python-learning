# w.a.p to create game function peint hihescore
import random
def game():
    print("you are play game ")
    score = random.randint(1,99)
    with open("hiscore.txt") as f:
        hiscore= f.read()
        if(hiscore == ""):
            hiscore = 0
        else:
            hiscore = int(hiscore)
    print(f"your score{score}")
    if(score>hiscore):
        with open("hiscore.txt","w") as f:
            f.write(str(score))
    return(score)
            
        
game()