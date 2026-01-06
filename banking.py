from mutex import ReentrantMutex

class InsufficientFundsError(Exception):
    pass

class BankAccount:
    def __init__(self, account_id, initial_balance=1000):
        self.account_id = account_id
        self.balance = initial_balance
        self.mutex = ReentrantMutex()

class BankingSystem:
    def __init__(self, num_accounts = 12):
        self.accounts = {}
        for i in range(num_accounts):
            self.accounts[i] = BankAccount(i)
    
    def deposit(self, account_id, amount):
        account = self.accounts[account_id]
        account.mutex.acquire()
        try:
            account.balance += amount
            return account.balance
        finally:
            account.mutex.release()
    
    def withdraw(self, account_id, amount):
        account = self.accounts[account_id]
        account.mutex.acquire()
        try:
            if account.balance < amount:
                raise InsufficientFundsError()
            account.balance -= amount
            return account.balance
        finally:
            account.mutex.release()
    
    def get_balance(self, account_id):
        account = self.accounts[account_id]
        account.mutex.acquire()
        try:
            return account.balance
        finally:
            account.mutex.release()
    
    def get_total_money(self):
        total = 0
        for i in range(len(self.accounts)):
            self.accounts[i].mutex.acquire()
        try:
            for account in self.accounts.values():
                total += account.balance
        finally:
            for i in range(len(self.accounts) - 1, -1, -1):
                self.accounts[i].mutex.release()
        return total