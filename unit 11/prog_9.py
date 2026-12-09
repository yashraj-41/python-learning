# W.A.P TO CARTE METHOD OVERLODING
class animal:     #    this is parent class
    def sound(self):
        print("animal sound")
class dog(animal):
    def sound(self):
        print("dog is bark")
o = dog()
o.sound()