# W.A.P TO OPEN THREE FILE 1.TXT 2.TXT ,3.TXT ANY THSE FILE NOT PARSENT MESAGE WITHOT EXATING PROGARAM
try:
    with open("1.txt","r") as f:
        print(f.read())
except Exception as e:
    print(e)
try:
    with open("2.txt","r") as f:
        print(f.read())
except Exception as e:
    print(e)
try:
    with open("3.txt","r") as f:
        print(f.read())
except Exception as e:
    print(e)