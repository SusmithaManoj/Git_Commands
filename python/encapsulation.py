# class Bank:
#   def __init__(self,name,balance):
#     self.name=name
#     self.__balance=balance
#   def display(self):
#     print("Name",self.name)
#     print("Balance:",self.balance)
# b1=Bank("Susmitha",2000)
# b1.display()
# class ATM:
#     i-amount=int(input("Enter the intial amount:"))
#     w-amount=int(input("Enter the withdrawal amount:"))
#     d-amount=int(input("Enter the deposit amount:"))
#     def __init__(self,i-amount,w-amount,d-amount,b-amount):
#         self.i_amount=intialAmt
#         self.w_amount=withdrawalAmt
#         self.d_amount=depositAmt
#         self.b_amount=balanceAmt
#     def balance(self):
#         if self.i_amount<= self.b_amount:
#             bal=self.i_amount-self.w_amount
#             print(bal)

#         else:
#             print("insufficient balance")
# bank=ATM()
# bank.balance()
class ATM:
    def __init__(self,balance):
        self.balance=balance
    def deposit(self,amount):
        self.balance+=amount
    def withdraw(self,amount):
        if amount<=self.balance:
            self.balance-=amount
        else:
            print("Insufficient balance")
    def display_balance(self):
        print("Balance:",self.balance)
balance=int(input("Enter the intial amount:"))
deposit=int(input("Enter the withdrawal amount:"))
withdraw=int(input("Enter the deposit amount:"))
account=ATM(balance)
account.withdraw(withdraw)
account.display_balance()


        
        

        
