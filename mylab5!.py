class BankAccount: 
 
    def __init__(self, account_id, owner_name, balance=0.0): 
        if balance < 0: 
            raise ValueError(f'Balance cannot be negative!') 
        self.__account_id = account_id 
        self.__owner_name = owner_name 
        self.__balance = balance 
     
    def __del__(self): 
        if hasattr(self, '_BankAccount__account_id'): 
            print(f'Account {self.__account_id} ({self.__owner_name}) was closed') 
     
    def get_account_id(self): 
        return self.__account_id 
     
    def get_owner_name(self): 
   
 
   
 
        return self.__owner_name 
     
    def get_balance(self): 
        return self.__balance 
 
    def set_owner_name(self, owner_name):   
        self.__owner_name = owner_name 
     
    def deposit(self, amount): 
        result = False 
        if amount <= 0: 
            print(f'Deposit amount must be a positive number') 
        else: 
            self.__balance += amount 
            print(f'Deposited {amount:.2f} to account {self.__account_id}, new balance: {self.__balance:.2f}') 
            result = True 
        return result 
 
    def withdraw(self, amount): 
        result = False 
        if amount <= 0: 
            print(f'Withdrawal must be positive') 
        elif amount > self.__balance: 
            print(f'Insufficient funds, balance: {self.__balance:.2f}, requested: {amount:.2f}') 
        else: 
            self.__balance -= amount 
            print(f'Withdrawn {amount:.2f} from account {self.__account_id}, new balance: {self.__balance:.2f}') 
            result = True 
        return result 
 
    def show_account(self): 
        print(f'Account ID: {self.__account_id}, owner: {self.__owner_name}, balance: {self.__balance:.2f} UAH') 
 
    def __str__(self): 
        return f"Account({self.__account_id}, {self.__owner_name}, {self.__balance:.2f} UAH)" 
 
 
class Bank: 
 
    def __init__(self, bank_name): 
        self.__bank_name = bank_name 
   
 
   
 
        self.__accounts = []   
        print(f'Bank: {self.__bank_name} was created') 
     
    def __del__(self): 
        if hasattr(self, '_Bank__bank_name'): 
            print(f"Bank '{self.__bank_name}' was closed") 
     
    def add_account(self, account): 
        result = False 
        if not isinstance(account, BankAccount): 
            print(f'Object must be an instance of BankAccount class') 
        else: 
            account_exists = False 
            for existing_account in self.__accounts: 
                if existing_account.get_account_id() == account.get_account_id(): 
                    print(f'Account with ID {account.get_account_id()} already exists!') 
                    account_exists = True 
                    break 
             
            if not account_exists: 
                self.__accounts.append(account) 
                print(f"Account {account.get_account_id()} added to bank '{self.__bank_name}'") 
                result = True 
        return result 
     
    def remove_account(self, account_id): 
        result = False  
        for account in self.__accounts: 
            if account.get_account_id() == account_id: 
                self.__accounts.remove(account) 
                print(f'Account {account_id} removed from bank') 
                result = True 
                break 
 
        else: 
            print(f'Account {account_id} was not found') 
 
        return result 
 
    def find_account(self, account_id):   
        for account in self.__accounts: 
            if account.get_account_id() == account_id: 
                return account 
   
 
   
 
        return None 
     
    def sort_by_balance(self, reverse=True): 
        self.__accounts.sort(key=lambda account: account.get_balance(), reverse=reverse) 
        order = "descending" if reverse else "ascending" 
        print(f"Accounts sorted by balance ({order})") 
 
    def show_all_accounts(self): 
        if not self.__accounts: 
            print('No accounts in the bank was found') 
            return 
        print(f"\n{'='*50}") 
        print(f'Bank: {self.__bank_name}, total accounts: {len(self.__accounts)}') 
        print(f"{'-'*50}") 
        for i, account in enumerate(self.__accounts, start=1): 
            print(f'{i}. ', end='') 
            account.show_account() 
        print(f"{'='*50}\n") 
 
    def get_accounts_count(self):   
        return len(self.__accounts)   
     
    def get_total_balance(self):   
        total = sum(account.get_balance() for account in self.__accounts) 
        return total 
 
 
def main(): 
    print("\n" + "="*70) 
    print("Fair&Square Banking") 
    print("="*70 + "\n") 
 
    bank = Bank('ScamBank') 
     
    print("\nCreating Accounts") 
    account1 = BankAccount(101, "Pedro Pascal", 5000.0) 
    account2 = BankAccount(102, "Taras Shevchenko", 12000.50) 
    account3 = BankAccount(103, "Ivan Franko", 3500.75) 
    account4 = BankAccount(104, "Vasyl Symonenko", 8900.0) 
    account5 = BankAccount(105, "Votus Hanna", 150000.0) 
 
    print("\nTesting negative balance") 
    try: 
        bad_account = BankAccount(106, "Test User", -100.0) 
   
 
   
 
    except ValueError as e: 
        print(f"Error: {e}") 
     
    print("\nAdding Accounts to Bank") 
    bank.add_account(account1) 
    bank.add_account(account2) 
    bank.add_account(account3) 
    bank.add_account(account4) 
    bank.add_account(account5) 
 
    print("\nTesting duplicate ID") 
    duplicate = BankAccount(101, "Duplicate User", 1000.0) 
    bank.add_account(duplicate) 
 
    bank.show_all_accounts() 
 
    print("\nTesting Deposit (Integer and Float)") 
    account1.deposit(1000) 
    account1.deposit(250.50) 
    account1.deposit(-100) 
 
    print("\nTesting Withdrawal") 
    account2.withdraw(2000.50) 
    account3.withdraw(10000.0) 
    account3.withdraw(-50) 
 
    bank.show_all_accounts() 
 
    print("\nSorting by Balance (Descending)") 
    bank.sort_by_balance(reverse=True) 
    bank.show_all_accounts() 
 
    print("\nSorting by Balance (Ascending)") 
    bank.sort_by_balance(reverse=False) 
    bank.show_all_accounts() 
 
    print("\nFinding Account by ID") 
    found_account = bank.find_account(103) 
    if found_account: 
        print(f"Found: ", end="") 
        found_account.show_account() 
     
    print("\nBank Statistics") 
    print(f"Total accounts: {bank.get_accounts_count()}") 
    print(f"Total balance in bank: {bank.get_total_balance():.2f} UAH") 
    print("\nRemoving Account") 
    bank.remove_account(103) 
    bank.show_all_accounts() 
    print("\nTrying to Remove Non-existent Account") 
    bank.remove_account(9999) 
    print("\nFinal Bank Statistics") 
    print(f"Total accounts: {bank.get_accounts_count()}") 
    print(f"Total balance in bank: {bank.get_total_balance():.2f} UAH") 
    print("\n" + "="*70) 
    print("PROGRAM COMPLETED") 
    print("="*70 + "\n") 
    
if __name__ == "__main__": 
    main() 