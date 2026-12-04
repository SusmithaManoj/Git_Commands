class ATM:
    def bankingsystem(self):
        balance = 5000
        while True:
            print("\n===== ATM MENU =====")
            print("1. Check Balance")
            print("2. Deposit Money")
            print("3. Withdraw Money")
            print("4. Exit")

            choice = int(input("Enter your choice: "))

            if choice == 1:
                print("Your Balance is:", balance)

            elif choice == 2:
                amount = int(input("Enter deposit amount: "))
                balance = balance + amount
                print("Amount deposited successfully!")
                print("Current Balance:", balance)

            elif choice == 3:
                amount = int(input("Enter withdrawal amount: "))

                if amount <= balance:
                    balance = balance - amount
                    print("Please collect your cash.")
                    print("Remaining Balance:", balance)
                else:
                    print("Insufficient Balance!")

            elif choice == 4:
                print("Thank you for using ATM!")
                break

            else:
                print("Invalid Choice! Please try again.")
a=ATM()
a.bankingsystem()


# from abc import ABC, abstractmethod

# # Abstract Class
# class ATM(ABC):

#     def __init__(self):
#         self.balance = 5000

#     @abstractmethod
#     def check_balance(self):
#         pass

#     @abstractmethod
#     def deposit_money(self):
#         pass

#     @abstractmethod
#     def withdraw_money(self):
#         pass


# # Child Class
# class Banking(ATM):

#     def check_balance(self):
#         print("Your Balance is:", self.balance)

#     def deposit_money(self):
#         amount = int(input("Enter deposit amount: "))
#         self.balance = self.balance + amount
#         print("Amount deposited successfully!")
#         print("Current Balance:", self.balance)

#     def withdraw_money(self):
#         amount = int(input("Enter withdrawal amount: "))

#         if amount <= self.balance:
#             self.balance = self.balance - amount
#             print("Please collect your cash.")
#             print("Remaining Balance:", self.balance)
#         else:
#             print("Insufficient Balance!")

#     def bankingsystem(self):
#         while True:
#             print("\n===== ATM MENU =====")
#             print("1. Check Balance")
#             print("2. Deposit Money")
#             print("3. Withdraw Money")
#             print("4. Exit")

#             choice = int(input("Enter your choice: "))

#             if choice == 1:
#                 self.check_balance()

#             elif choice == 2:
#                 self.deposit_money()

#             elif choice == 3:
#                 self.withdraw_money()

#             elif choice == 4:
#                 print("Thank you for using ATM!")
#                 break

#             else:
#                 print("Invalid Choice! Please try again.")


# # Object Creation
# a = Banking()
# a.bankingsystem()


# class ATM:
#     def __init__(self):
#         self.balance = 5000

#     def check_balance(self):
#         print("Your Balance is:", self.balance)

#     def deposit_money(self):
#         amount = int(input("Enter deposit amount: "))
#         self.balance = self.balance + amount
#         print("Amount deposited successfully!")
#         print("Current Balance:", self.balance)

#     def withdraw_money(self):
#         amount = int(input("Enter withdrawal amount: "))

#         if amount <= self.balance:
#             self.balance = self.balance - amount
#             print("Please collect your cash.")
#             print("Remaining Balance:", self.balance)
#         else:
#             print("Insufficient Balance!")

#     def bankingsystem(self):
#         while True:
#             print("\n===== ATM MENU =====")
#             print("1. Check Balance")
#             print("2. Deposit Money")
#             print("3. Withdraw Money")
#             print("4. Exit")

#             choice = int(input("Enter your choice: "))

#             if choice == 1:
#                 self.check_balance()

#             elif choice == 2:
#                 self.deposit_money()

#             elif choice == 3:
#                 self.withdraw_money()

#             elif choice == 4:
#                 print("Thank you for using ATM!")
#                 break

#             else:
#                 print("Invalid Choice! Please try again.")


# a = ATM()
# a.bankingsystem()
