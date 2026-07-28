#-----------------------
#Bank management system
#First python OOP project
#created by Hiba
#-----------------------
class Customer:
    def __init__(self,name,id,phone):
        self.name=name
        self.id=id
        self.phone=phone
        
class BankAccount:
    def __init__(self,account_number,balance,owner):
        self.account_number=account_number
        self.balance=balance
        self.owner=owner
    def deposit(self,amount):
        self.balance+=amount
    def withdraw(self,amount):
        if self.balance>=amount:
             self.balance-=amount
             print("Done!")
        else: 
            print("insufficient balance")
    def show_balance(self):
        print(f"{self.owner},your balance is : {self.balance}")
class Bank:
    def __init__(self):
        self.accounts=[]
    def create_account(self):
        account_number=input("eneter your account number : ")
        balance=0
        owner=input("enter your name : ")
        account=BankAccount(account_number,balance,owner)
        self.accounts.append(account)
    def show_accounts(self):
        for account in self.accounts :
            print("==================")
            print(account.owner)
            print(account.account_number)
            print(account.balance)
    def find_account(self,account_number):
        for account in self.accounts:
            if account.account_number==account_number:
                return account
        return None
    def delete_account(self,account_number):
        account=self.find_account(account_number)
        if account is None :
            print("Account not found")
        else: 
            self.accounts.remove(account)
            print("Account deleted successfully.")
    def deposit(self,account_number):
        account=self.find_account(account_number)
        if account is None:
            print("Account not found")
        else:
            amount=float(input("Enter the amount : "))
            account.deposit(amount)
            
    def withdraw(self,account_number):
        account=self.find_account(account_number)
        if account is None:
            print("Account not found")
        else:
            amount=float(input("enter the amount : "))
            if account.balance<amount:
                print("insufficient balance")
            else:
                account.withdraw(amount)
bank=Bank()
while True : 
    print("==========Menu==========")
    print("1-creat account")
    print("2-show all accounts")
    print("3-search account")
    print("4-deposit")
    print("5-withdraw")
    print("6-delete account")
    print("7-exit")
    choice=int(input("choose:"))
    if choice==1:
        bank.create_account()
    elif choice==2:
        bank.show_accounts()
    elif choice==3:
        account_number=input("enter account number :")
        account=bank.find_account(account_number)
        if account is None :
            print("account not found ")
        else:
            print(account.owner)
            print(account.account_number)
            print(account.balance)
    elif choice==4:
        account_number=input("enter account number : ")
        bank.deposit(account_number)
    elif choice==5:
        account_number=input("enter account number : ")
        bank.withdraw(account_number)
    elif choice==6:
        account_number=input("enter account number : ")
        bank.delete_account(account_number)
    elif choice==7:
        print("Goodbye")
        break
    else:
        print("invalid choice")
        
        
            
        
    
       