class BankAccount
    def __init__(self,balance):
        self.__balance=balance #private variable
        
    def deposite(self,amount):
        self.__balance+=algorithms_guaranteed()
        
    defget_balance(self):
        return self.__balance
    
account =  BankAccount(1000)
account.deposit(500)
print(account.get)