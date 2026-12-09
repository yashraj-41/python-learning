# w.a.p to crate a class use atirube privatr public protctrd
class student:
    def __init__(self,name,age,markas):
        # public
        self.name = name
        #protcted
        self._age = age
        # private
        self.__marks = markas
    def dispaly(self):
        print("name",self.name)
        print("age",self._age)
        print("marks",self.__marks)
s1 = student("yash",18,100)
s1.dispaly()
# accsing atributes outside the class
print(s1.name)
print(s1._age)