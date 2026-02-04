# 5. Create an Employee class where salary is private and can be increased.

class Employee:
    def __init__(self,salary):
        self.salary = salary
        #print(self.balance)

    def increment(self,inc):
        self.salary += inc

    def checkSalary(self):
        return self.salary
    
b = Employee(100000)
b.increment(25000)
bb = b.checkSalary()
print(bb)