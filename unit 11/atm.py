# atm project
class atm:
    def __init__(self,name,account_no,pin,blance):
        self.name = name
        self.account_no = account_no
        self.__pin = pin
        self.__blance = blance
    def cheak_balnce(self):
        print("avilable balance is ",self.__blance)
    def verify_pin(self,pin):
        return self.__pin == pin
    def deposit(self,amount):
        if amount > 0:
            self.__blance += amount
            print("ammount is deposit")
        else:
            print("invalid amount")
    def withrol(self,amount):
        if amount <= 0:
            print("invalid ammount")
        elif amount <= self.__blance:
            self.__blance -= amount
            print("place collact your ammount")
        else:
            print("apke account mai etana bllace nahi hai")

    def display_detial(self):
        print("\naccount holder",self.name)
        print("account nummber",self.account_no)

# CRATING ATM OBJ
atm  = atm("yash",454636,4040,99999999999)

print("wellcome to atm")
pin = int(input("enter your pin no"))
if atm.verify_pin(pin):
    atm.display_detial()
    while True:
        print("\n1.cheak blance")
        print("2.deposit")
        print("3. withoral")
        print("4. exiat")

        choise = input("enter your choise")
        if choise == "1":
            atm.cheak_balnce()
        elif choise =="2":
            amount = int(input("enter your deposite amount"))
            atm.deposit(amount)
        elif choise == "3":
            amount = int(input("enter your deposite amount"))
            atm.withrol(amount)
        elif choise == "4":
            print("thanku for useing laxmi atm")
            break
        else:
            print("invalid choise")

else:
    print("incoract PIN")
