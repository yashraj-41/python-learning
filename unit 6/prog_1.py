# W.A.P TO FIND LASEST NO OF 4 NO ENTER BY USER
a = int(input("enter the value of a = "))
b = int(input("enter the value of b = "))
c = int(input("enter the value of c = "))
d = int(input("enter the value of d = "))
if(a>b and a>c and a>d):
   print(" a is larset no")
elif(a<b and b>c and b>d):
   print(" b is larset no")
elif(c>b and a<c and c>d):
   print(" c is larset no")
else:
   print(" d id larset")
