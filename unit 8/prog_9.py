# W.A.P TO FIND FACTORIAL W.A.H.O FUNNCTION 
def factroial(n):
    if(n==1 or n == 0):
        return 1
    return n*factroial(n-1)
n = int(input("enter your factorial no = "))
print(factroial(n))