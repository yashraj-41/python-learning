# W.A.P TO CRATE MULTIPLE INHATECE
class parent:
    def dispaly_parent(self):
        print("this is parent class")
class child:
    def dispaly_child(self):
        print("thiis is chid class")
class son_child(child,parent):
    def dispaly_son_child(self):
        print("this is son_child class")
b = son_child()
b.dispaly_parent()
b.dispaly_child()
b.dispaly_son_child()