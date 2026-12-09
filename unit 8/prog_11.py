# W.A.P TO REVSE AND RETUAN VALUE W.T.H.O FUN
def revrse(n):
    rev = 0
    while(n>0):
        rev = (rev*10) + (n % 10)
        n = n // 10
    return rev
n = int(input("enter your no = "))
print(f"the revase no is = ",revrse(n))
