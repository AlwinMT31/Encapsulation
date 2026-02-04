# 2. Create a BankAccount class with private balance and methods to deposit and check balance.
class BankAccount:
    def __init__(self,balance):
        self.__balance = balance
        #print(self.balance)

    def deposit(self,dm):
        self.__balance += dm

    def checkBalance(self):
        return self.__balance
    
b = BankAccount(10000)
b.deposit(6000)
bb = b.checkBalance()
print(bb)