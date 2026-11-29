from abc import ABC,abstractmethod
from datetime import datetime
class InsufficientFundsError(Exception):
    pass
class Account(ABC):
    def __init__(self,acc_id:str,name,balance):
        self.account_id=acc_id
        self.name=name
        if balance<0.0:
            raise ValueError("balance must be greater than zero")
        else:
            self._balance=balance
        self._transaction=[]
        self._transaction.append({"type":'open_deposit',"amount":balance,'balance':self._balance,"timestamp": datetime.now().isoformat()})
    @property
    def balance(self):
        return self._balance
    
    def deposit(self,amount):
        if amount>0.0:
            self._balance+=amount
            self._transaction.append({"type":'deposit',"amount":amount,'balance':self._balance,"timestamp": datetime.now().isoformat()})
        else:
            raise ValueError("deposit amount must be grater than zero")
    @abstractmethod
    def withdraw(self,amount:float)->None:
        pass
    @property
    def transaction(self):
        return list(self._transaction)
    
class Savings(Account):
    def __init__(self,acc_id,name,balance):
        super().__init__(acc_id,name,balance)
    def withdraw(self,amount):
       if amount>0.0:
            if self._balance-amount>=500:
                self._balance-=amount
                self._transaction.append({"type":'withdraw',"amount":amount,'balance':self._balance,"timestamp": datetime.now().isoformat()})
            else:
                raise InsufficientFundsError("balance should not be less than 500 after withdraw")
       else:
            raise ValueError("withdraw amount must be greater than zero ")
class Current(Account):
    def __init__(self,acc_id,name,balance):
        super().__init__(acc_id,name,balance)
    def withdraw(self,amount):
       if amount>0.0:
            if self._balance-amount>=-10000.0:
                self._balance-=amount
                self._transaction.append({"type":'withdraw',"amount":amount,'balance':self._balance,"timestamp": datetime.now().isoformat()})
            else:
                raise InsufficientFundsError("balance should not be less than -10000 after withdraw")
       else:
            raise ValueError("withdraw amount must be greater than zero")
if __name__ == "__main__":
    # 1. Abstract base class cannot be instantiated directly
    try:
        Account("000", "Ghost", 1000)
    except TypeError as err:
        print(f"[PASS] ABC blocked direct instantiation -> {err}")

    # 2. Savings account valid & invalid operations
    sav = Savings("ACC-101", "Praveen", 1000.0)
    sav.deposit(500.0)
    sav.withdraw(400.0)
    print(f"[PASS] Savings balance after deposit/withdraw: {sav.balance}")

    try:
        sav.withdraw(700.0) 
    except InsufficientFundsError as err:
        print(f"{err}")

    # 3. Read-only balance property protection
    try:
        sav.balance = 99999.0
    except AttributeError as err:
        print(f"{err}")

    # 4. Current account overdraft valid & invalid operations
    cur = Current("ACC-202", "Praveen", 1000.0)
    cur.withdraw(6000.0) 
    print(f"{cur.balance}")

    try:
        cur.withdraw(6000.0) 
    except InsufficientFundsError as err:
        print(f"{err}")
    
    # 5. Inspect audit log
    print(f"[PASS] Savings ledger entries: {len(sav.transaction)} -> {sav.transaction}")
    sav.deposit(1000.0)
    try:
        sav.withdraw(700.0)
    except InsufficientFundsError as err:
        print(f"{err}")
        
        