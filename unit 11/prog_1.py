# W.A.P TO CRATE A CLASS 2 - D  VECTOR ANOTER CLASS REPASENT 3-D VECTOR
class twod_vector:
    def __init__(self,i,j):
        self.i = i
        self.j = j
    def show(self):
        print(f"the vector is {self.i}i + {self.j}j")
class threed_vector(twod_vector):
    def __init__(self,i,j,k):
        super().__init__(i, j)
        self.k = k
    def show(self):
        print(f"the vector is {self.i}i + {self.j}j +{self.k}k")
a = twod_vector(5,6)
a.show()
b = threed_vector(7,6,9)
b.show()