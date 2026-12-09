# w.a.p  to carte a hybrid inheritance
class parson:
    def info_person(self):
        print(" thos is parson class")

class student(parson):
    def info_student(self):
        print("this is a studebt class")
class empolye(parson):
    def info_emoply(self):
        print("this is emoly class")  
class working_student(student,empolye):
    def info_working_student(self):
        print("this is a workin_student class")

obj = working_student()
obj.info_person()
obj.info_emoply()
obj.info_student()
obj.info_working_student()
