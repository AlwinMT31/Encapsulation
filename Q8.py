# 8. Create an ATM class with hidden PIN and verification method.

class ATM:
    def __init__(self,pin):
        self.pin = pin

    def check(self,pwd):
        return self.pin == pwd

u=ATM(123)
a=u.check(123)
b=u.check(321)
print(a,b)