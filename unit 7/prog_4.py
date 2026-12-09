# W.A.P TO FIND NO ARE PRIME YA NO WHILE USING LOOP
n = int(input("enter ypur no = "))
for i in range(2,n):
    if(n%i==0):
        print(" no is not prime")
else:
    print("no is peime number")
