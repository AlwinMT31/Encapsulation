# 4. Create a User class that hides password and verifies it using a method.

class User:
    def __init__(self,password):
        self.password = password

    def check(self,pwd):
        return self.password == pwd

u=User("jjk")
a=u.check("jjk")
b=u.check("kkj")
print(a,b)