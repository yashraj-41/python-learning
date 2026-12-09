# W.A.P TO FIND SPICFIC WORD IN FILE
with open("test.txt","r") as f:
   contant =  f.read()
if "yashraj" in contant:
   print(f"yashraj this is fondend")
else:
   print("yashraj is not fonded")