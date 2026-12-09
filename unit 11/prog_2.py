# W.A.P TO CARTE A DEMONSTRING SINGLE CLASS
class parent:
    def dispaly_parent(self):
        print("this class is parent class")
class child(parent):
    def dispaly_child(self):
        print ("this class is child class ")

b = child()
b.dispaly_parent()
b.dispaly_child()