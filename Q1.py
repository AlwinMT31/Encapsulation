# ENCAPSULATION OOP PRACTICE QUESTIONS

# 1. Create a Student class where marks are private and accessed using getter method.

class Student:
    def __init__(self,marks):
        self.__marks = marks
    
    def get_marks(self):
        return self.__marks

s = Student(90)
s1=s.get_marks()
print(s1)       
