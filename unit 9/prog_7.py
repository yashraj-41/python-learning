# W.A.P TO COUNT FILE words
with open("poem.txt","r") as f:
   contant =  f.read()
   word = contant.split() 

count = len(word)
print(count)
