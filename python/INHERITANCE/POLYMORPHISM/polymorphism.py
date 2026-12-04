class Card():
    def pay(self):
        print("card payment success")
class Cash():
    def pay(self):
        print("cash payment success")
class UPI():
    def pay(self):
        print("upi payment success")
payments=[Card(),Cash(),UPI()]

for payment in payments:
    payment.pay()