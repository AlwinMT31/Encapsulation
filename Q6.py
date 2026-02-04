# 6. Create a Car class with private speed and methods accelerate and brake.

class Car:
    def __init__(self,speed):
        self.speed = speed
    
    def brake(self,r):
        self.speed-=r
        return self.speed
    
    def accelerate(self,i):
        self.speed+=i
        return self.speed


c=Car(120)
b = c.brake(10)
a = c.accelerate(20)
print(a,b)
