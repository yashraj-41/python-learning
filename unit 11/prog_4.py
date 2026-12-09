# W.A.P TO CRATE A MULTILEAL CLASS  INHARETAC
class gendfater:
    def dispaly_gandfater(self):
         print("this class is gandfather classs")
class father(gendfater):
    def dispaly_father(self):
         print("this class is parent  classs")
class child(father):
    def dispaly_child(self):
        print("this class is child classs")
obj = child()
obj.dispaly_gandfater()
obj.dispaly_father()
obj.dispaly_child()