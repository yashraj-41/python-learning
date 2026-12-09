# W.A.P TO REOLCE SETAN TO YAASHRAJ
word = "setan"
with open("replce.txt","r") as f:
    contan = f.read()
newcontant = contan.replace(word,"yashraj")

with open("replce.txt","w") as f:
    f.write(newcontant)