import time

from banking import BankingSystem
from threads import ATMThread, AuditorThread

def main():
    print("=== Banking System Demo ===")
    
    bank = BankingSystem(num_accounts=12)
    
    print(f"Initial total money: ${bank.get_total_money()}")
    
    atm_threads = [ATMThread(i, bank) for i in range(3)]
    auditor = AuditorThread(bank)
    
    auditor.start()
    for atm in atm_threads:
        atm.start()
    
    time.sleep(5)
    
    for atm in atm_threads:
        atm.join()
    
    print(f"Final total money: ${bank.get_total_money()}")
    print("Demo complete!")

if __name__ == "__main__":
    main()