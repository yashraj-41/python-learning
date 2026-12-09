#  W.A.P TO CARTE CLASS TO FIND SQURE CUBE AND SQURE ROOT
class calucaleter:
    def __init__(self,n):
        self.n = n
    def squre(self):
        print(f"the squre is {self.n*self.n}")
    def cube(self):
        print(f"the cube is {self.n*self.n*self.n}")
    def squre_root(self):
        print(f"the squre root is {self.n**1/2}")
c = calucaleter(2)
c.squre()
c.squre_root()
c.cube()
