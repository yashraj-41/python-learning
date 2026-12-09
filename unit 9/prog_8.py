# W.A.P TO USER INPUT 3 STUDENT NAME IN FILE STORE 
def user_valuse(s1,s2,s3):
    with open("test.txt","w") as f:
        f.write(s1 + "\n")
        f.write(s2 + "\n")
        f.write(s3 + "\n")
print("name save sucsfuly")
s1 = input("enter sudent name = ")
s2 = input("enter sudent name = ")
s3 = input("enter sudent name = ")
user_valuse(s1,s2,s3)