# W.A.P TO CRATE TO HIERARCIAL INHARTANCE
class animal:
    def eat(self):
        print("aniaml is eating thnku")
class dog(animal):
    def bark(self):
        print("dog is  baraking")
class cat(animal):
    def mow(self):
        print('cat is mow')
        # THIS IS FOR CAT
a = cat()
a.eat()
a.mow()
#   THIS FOR DOG
b = dog()
b.eat()
b.bark()
