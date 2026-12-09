# W.AP TO CRATE POLYMORPHISM
class dog:
    def sound(self):
        print("dog bark")
class cat:
    def sound(self):
        print("cat mow")
a = dog()
b = cat()
a.sound()
b.sound()
