# W.A.P TO BE CHAK NO ARE PRIME YA NOT WITH THE HELP OF FUN
def primeno(n):
    if n <= 1:
        return False
    for i in range(2,n):
        if(n % i == 0):
            return False
    return True
n = int(input("enter your cheak value = "))
if(primeno(n)):
    print(n,"no is peime ")
else:
    print(n,"no is not prime")
            
