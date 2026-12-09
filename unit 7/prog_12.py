# W.A.P TO FIND DIGAT HIST NO
n = int(input("enter your value = "))
largest = 0

while(n>0):
    digit = n % 10 

    if(digit > largest):
        largest = digit
    n = n // 10
print("larset no is ",largest)
