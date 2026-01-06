import threading
import time
import random

from banking import BankingSystem, InsufficientFundsError

class ATMThread(threading.Thread):
    def __init__(self, atm_id, banking_system, num_operations=20):
        super().__init__()
        self.atm_id = atm_id
        self.banking_system = banking_system
        self.num_operations = num_operations
    
    def run(self):
        for _ in range(self.num_operations):
            source_id = random.randint(0, 11)
            dest_id = random.randint(0, 11)
            while dest_id == source_id:
                dest_id = random.randint(0, 11)
            amount = random.randint(10, 500)
            try:
                self.banking_system.withdraw(source_id, amount)
                self.banking_system.deposit(dest_id, amount)
            except InsufficientFundsError:
                pass
            time.sleep(0.01)

class AuditorThread(threading.Thread):
    def __init__(self, banking_system):
        super().__init__(daemon=True)
        self.banking_system = banking_system
    
    def run(self):
        while True:
            print(f"Current total money: ${self.banking_system.get_total_money()}")
            time.sleep(1)