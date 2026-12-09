# W.A.P TO CREAT A CLASS STUDENT CRATE OBJ AND DISPALY
class student:
    def __init__(self,name,age,branch):
        self.name = name
        self.age = age
        self.branch = branch
    def dispaly(self):
        print("name",self.name)
        print("agr",self.age)
        print("branch",self.branch)
s1 = student("yash",18,"AIDS")
s1 = s1.dispaly()