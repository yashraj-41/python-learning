# W.A.P TO COUAT DIGIAT W.A.H.O FUNCTION
def count_di(n):
    count = 0

    while(n>0):
        n = n//10
        count += 1
    return count
n = int(input("entter you no   =  "))
print(count_di(n))