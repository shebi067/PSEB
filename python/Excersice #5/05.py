# Exercise 5: Bank account with history
# Make a BankAccount with a private balance and a private history list. deposit() must
# refuse 0 or less, withdraw() must refuse more than the balance, and both must save a
# line in the history. Add get_balance() and show_history()


class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner  
        self.__balance = balance
        self.__history = []
    
    def deposit(self, amount):
        if amount <= 0:
            print("Invalid deposit amount.")
            return
        self.__balance += amount
        self.__history.append(f"Deposited {amount}")

    def withdraw(self, amount):
        if amount < 0:
            print("Invalid Amount")
            return
        if amount > self.__balance:
            print("Insufficient Balance")
            return
        self.__balance -= amount
        self.__history.append(f"Withdrwal {amount} ")

    def get_balance(self):
        return self.__balance

    def show_history(self):
        print("Transaction History:")
        for item in self.__history:
            print(" -", item)

    
account = BankAccount("Ali", 5000)
account.deposit(3000)
account.deposit(-500)
account.withdraw(2000)
account.withdraw(20000)

print("Current Balance:", account.get_balance())
account.show_history()

    