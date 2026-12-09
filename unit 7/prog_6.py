# W.A.P TO FIND FACTORIAL WTH THE HELP OF LOOP
n = int(input("enter your value"))
product = 1
for i  in range(1,n+1):
    product = product * i
    print(f"the factotial of {n} is {product}")