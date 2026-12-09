 # W.A.P TO CARTE TO CONASTUCTER INHARECHE
class parson:
    def __init__(self,name,age):
        self.name = name
        self.age = age
    def info_parson(self):
        print("name",self.name)
        print("age",self.age)
class student(parson):
    def __init__(self, name, age,roll):
        super().__init__(name, age)
        self.roll = roll
    def info_student(self):
        print("roll", self.roll)
o = student("yashraj",17,555)
o.info_parson()
o.info_student()