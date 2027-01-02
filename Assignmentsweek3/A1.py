# Create class with methods: deposit, withdraw, display balance
class Account:
    def __init__(self,balance,acc_no):
        self.acc_no = acc_no
        self.balance = balance

    def withdraw(self,amt):
        if amt <= self.balance:
            self.balance -= amt
            print("Rs",amt,"was debited")
            print("Total balance-",self.balance)
        else:
            print("Insufficient balance")

    def deposit(self,amt):
        self.balance += amt
        print("Rs",amt,"was credited")
        print("Total balance-",self.balance)

    def bal(self):
        return self.balance
acc1=Account(10000,1234)#object
acc2=Account(5000,1235)
print("Acc no 1-",acc1.balance,acc1.acc_no)
print("Acc no 2-",acc2.balance,acc2.acc_no)
acc1.withdraw(5000)
acc2.deposit(5000)