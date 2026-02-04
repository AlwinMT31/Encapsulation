# 9. Create a Book class where price is private and cannot be negative.


class Book:
    def __init__(self,price):
        if(price>0):
            self.price = price
        else:
            self.price = 0
    
    def display(self):
        return self.price
    
p=Book(1500)
print(p.display())