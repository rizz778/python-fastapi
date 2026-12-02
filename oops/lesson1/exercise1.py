class BankAccount:

    def __init__(self,owner,balance=0):
        self._owner=owner
        self._balance=balance
    
    def deposit(self,amount):
        if amount<=0:
             ValueError("Deposit amount must be positive.")

        self._balance+=amount
    
    def withdraw(self,amount):
        if amount<=0:
            ValueError("Withdramount must be positive.")

        if self._balance<amount:
            ValueError("Insufficient funds")

        self._balance-=amount
    
    def transfer(self,target,amount):
        if amount<=0:
            ValueError("Transfer amount must be positiv")
        
        self.withdraw(amount)
        target.deposit(amount)

    
    def __repr__(self):
        return f"BankAccount(owner='{self._owner}', balance={self._balance})"     


account=BankAccount("Suvir",100)
account.withdraw(10) #90
account.deposit(50) # 140
account2=BankAccount("Yash",200)
account.transfer(account2,20)
print(account)
print(account2)