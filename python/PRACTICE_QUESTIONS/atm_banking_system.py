class ATMBankingSystem:
    def __init__(self):
        self.balance=5000
    def check_balance(self):
        print("YOUR BALANCE:",self.balance)


    def deposit_amount(self):
        deposited=int(input("Enter deposit amount:"))
        if deposited>=0:
            self.balance=self.balance+deposited
            print("Remaining-balance:",self.balance)
        else:
            print("Invalid Amount")
        

    def withdrawal_amount(self):
        withdraw=int(input("Enter withdraw amount: "))
        if withdraw<=self.balance:
            
            self.balance=self.balance-withdraw
            print("Remaining-Balance:",self.balance)
        else:
            print("Insufficient balance")
a=ATMBankingSystem()
a.check_balance()
a.deposit_amount()
a.withdrawal_amount()



# class ATMBankingSystem:

#     def __init__(self, balance=5000):
#         self.balance = balance

#     def deposit_amount(self):
#         deposited = int(input("Enter deposit amount: "))

#         if deposited > 0:
#             self.balance = self.balance + deposited
#             print("Deposited Amount:", deposited)
#             print("Available Balance:", self.balance)
#         else:
#             print("Invalid Amount")

#     def withdrawal_amount(self):
#         withdraw = int(input("Enter withdrawal amount: "))

#         if withdraw > 0 and withdraw <= self.balance:
#             self.balance = self.balance - withdraw
#             print("Withdrawn Amount:", withdraw)
#             print("Available Balance:", self.balance)
#         else:
#             print("Insufficient Balance or Invalid Amount")

#     def check_balance(self):
#         print("Current Balance:", self.balance)


# a = ATMBankingSystem()

# a.deposit_amount()
# a.withdrawal_amount()
# a.check_balance()
