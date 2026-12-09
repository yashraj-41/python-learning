#  W.A.P TO CONVERT TO UPPER CASE
with open("test.txt","r") as f:
    contant = f.read()
upper_conant = contant.upper()
with open("test.txt","w") as f:
    f.write(upper_conant)

