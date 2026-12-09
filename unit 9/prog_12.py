#  W.A.P TO CONVERT TO revase line CASE
with open("test.txt","r") as f:
    contant = f.read()
revse = reversed("test.txt")
with open("test.txt","w") as f:
    f.write(revse)
