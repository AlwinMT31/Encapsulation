# 3. Create a Person class where age is private and cannot be negative.

class Person:
    def __init__(self,age):
        if(age>0):
            self.age = age
        else:
            self.age = 0
    
    def display(self):
        return self.age
    
p=Person(15)
print(p.display())