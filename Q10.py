#new change

class Result:
    def __init__(self):
        self.__marks = []

    def add(self, m):
        self.__marks.append(m)

    def show(self):
        print(self.__marks)

r = Result()
r.add(50)
r.add(49)
r.add(40)

r.show()
