# W.A.P TO CRATE A CLASS USING STASIC METHOD TO CHEAK EVEEN ODD
class number:
    @staticmethod
    def cheak(n):
        if(n%2==0):
            print(f"this no is eveen",n)
        else:
            print(f"this no is odd",n)
number.cheak(10)
number.cheak(3)