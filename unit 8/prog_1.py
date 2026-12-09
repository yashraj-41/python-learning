# W.A.P TO FIND THREE HIHSAT NO WITH THE HELP OF FUNCTION
def hisart_find(a,b,c):
    if(a>b and a>c):
       return a
    elif(b>a and b>c):

        return b
    else:
        return c

a = int(input("enter you a value = "))
b = int(input("enter you b value = "))
c = int(input("enter you c value = "))

print(hisart_find(a,b,c))