# W.A.P TO COPY FILE
with open("test.txt","r") as f:
    contant = f.read()
with open("copy.txt","w") as f:
    f.write(contant)
