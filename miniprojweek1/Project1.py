#SIMPLE ATM SIMULATOR
#balance
#b=balance+amt - deposit
#b=balance-amt - withdraw
def login(userpin):
    return userpin==1234

def checkbalance(current):
    print("Balance- " + str(current)+"\n")
    return current

def deposit(current, money):
    print("Current balance- " + str(current)+"\n")
    current = current + money
    return current

def withdraw(current, money):
    if current>money:
        print("Current balance- " + str(current)+"\n")
        current=current-money
    else:
        print("Insufficient balance\n")
    return current

balance= 10000
pin=int(input("Enter Pin : "))
if login(pin) :
    while True:
        print("1. Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4.EXIT")
        choice = int(input("Enter your choice : "))
        if choice == 1:
            checkbalance(balance)
        elif choice == 2:
            amount= int(input("Enter (deposit) amount  : "))
            balance= deposit( balance,amount )

        elif choice == 3:
            amount = int(input("Enter (withdraw) amount : "))
            balance= withdraw(balance,amount)

        elif choice == 4:
            print("Thank you")
        else:
            print("Invalid choice")
            break
else:
        print("Entered wrong pin")

