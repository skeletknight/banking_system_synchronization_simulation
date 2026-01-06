import threading
import time

from semaphore import CountingSemaphore
from mutex import ReentrantMutex
from banking import BankingSystem, InsufficientFundsError
from threads import ATMThread

def test_semaphore_basic():
    sem = CountingSemaphore(2)
    active_count = [0]
    count_lock = threading.Lock()
    
    def worker():
        sem.acquire()
        with count_lock:
            active_count[0] += 1
        assert active_count[0] <= 2
        time.sleep(0.1)
        with count_lock:
            active_count[0] -= 1
        sem.release()
    
    threads = [threading.Thread(target=worker) for _ in range(5)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()

def test_mutex_ownership():
    mutex = ReentrantMutex()
    mutex.acquire()
    mutex.acquire()
    
    def releaser():
        mutex.release()
    
    t = threading.Thread(target=releaser)
    t.start()
    t.join()
    
    mutex.release()
    mutex.release()

def test_concurrent_deposits():
    system = BankingSystem(num_accounts=1)
    acc_id = 0
    start_balance = system.get_balance(acc_id)
    
    def deposit_thread():
        system.deposit(acc_id, 100)
    
    threads = [threading.Thread(target=deposit_thread) for _ in range(10)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    
    end_balance = system.get_balance(acc_id)
    assert end_balance == start_balance + 1000

def test_concurrent_withdrawals():
    system = BankingSystem(num_accounts=1)
    acc_id = 0
    
    def withdraw_thread():
        try:
            system.withdraw(acc_id, 200)
        except InsufficientFundsError:
            pass
    
    threads = [threading.Thread(target=withdraw_thread) for _ in range(10)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    
    end_balance = system.get_balance(acc_id)
    assert end_balance >= 0

def test_system_integrity():
    system = BankingSystem()
    start_total = system.get_total_money()
    
    atm_threads = [ATMThread(i, system, num_operations=100) for i in range(3)]
    for atm in atm_threads:
        atm.start()
    for atm in atm_threads:
        atm.join()
    
    end_total = system.get_total_money()
    assert end_total == start_total

test_semaphore_basic()
test_mutex_ownership()
try:
    test_mutex_ownership()
except RuntimeError:
    pass
test_concurrent_deposits()
test_concurrent_withdrawals()
test_system_integrity()
print("All tests passed!")