# W.A.P TO CHALUATE LIST SUM AND AVRGE 
def sum_avrge(n):
    total =sum(n)
    avg = total / len(n)
    return total,avg
n = [10,20,30,40]
s,avg = sum_avrge(n)
print("sum",s)
print("avrge",avg)