# w.a.p to user se markes lena hai or har sub mai 33 no hai tu pass varna fail or last mai aver 40% se  hai tu passs
dsa = int(input("enter the markes of dsa = "))
oops = int(input("enter the markes of oops = "))
dbms = int(input("enter the markes of dbms = "))
par = (100)*(dsa + dbms + oops) / 300

if(par>= 40 and dsa >= 33 and oops >= 33 and dbms >= 33):
    print(" you are pass ",par )
else:
    print(" we are sory you are fail try next year ",par)
