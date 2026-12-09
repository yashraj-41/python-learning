# W.A.P TO FIND SUM OF NATURAL NUMBER WITH HELAP OF RECCARSION
def sum(n):
    if(n==1):
        return 1
    return sum(n-1) + n
print(sum(4))
