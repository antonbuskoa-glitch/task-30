class Logger:
    instance = None
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(Logger, cls).__new__(cls)
        return cls._instance
    def log(self, message):
        print(f"[LOG]: {message}")
class BankAccount:
    def __init__(self, accountNumber, balance=0):
        self.accountNumber = accountNumber
        self.balance = balance
        self.logger = Logger()
    def deposit(self, amount):
        if amount <= 0:
         raise ValueError("сума поповнення має бути більшою за 0")
        self.balance += amount
        self.logger.log(
            f"рахунок {self.accountNumber}: поповнення на {amount}. баланс: {self.balance}"
        )
    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("сума зняття має бути більшою за 0")
        if amount > self.balance:
            self.logger.log(
                f"рахунок {self.accountNumber}: невдала спроба зняття {amount}. баланс: {self.balance}"
            )
            raise Exception("недостатньо коштів на рахунку")
        self.balance -= amount
        self.logger.log(
            f"рахунок {self.accountNumber}: зняття {amount}. баланс: {self.balance}"
        )