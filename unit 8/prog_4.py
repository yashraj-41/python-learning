# W.A.P TO PARINT PAATAN WITH HELP OF FUNCTION
def pattan(n):
    if(n==0):
        print("")
        return
    print("☺"*n)
    pattan(n-1)
pattan(5)