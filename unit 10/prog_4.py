# W.A.P TO CRATE STUDENT CLASS CALUCALE MARKS AND PASSTAGE
class student:
    def __init__(self,name,m1,m2,m3):
        self.name = name
        self.m1 = m1
        self.m2 = m2
        self.m3 = m3
    def total_marks(self):
        return self.m1 +  self.m2 + self.m3
    def parstange(self):
        return (self.total_marks()/300)*100
    def dispaly(self):
        print("name",self.name)
        print("total marks",self.total_marks())
        print("parstage",self.parstange(),"%")
s1 = student("yash",80,90,100)
s1.dispaly()
