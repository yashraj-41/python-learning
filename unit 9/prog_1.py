# W.A.P TO   read poem
f = open("poem.txt")
consider = f.read()
if("ram" in consider):
    print("ram es mai hai ")
else:
    print("ram esme nahi hai")

f.close()