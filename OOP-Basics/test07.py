
#encapsulation: binding the data member with member function => they will act as single entity
# hiding the data and providing access to the data outside the class using getter and setter

class My_Account:
    __my_balance = 10000

    @classmethod
    def deposit(cls, amount): #setter
        cls.__my_balance += amount
        print(f"Deposited: {amount}. New Balance: {cls.__my_balance}")

    @classmethod
    def withdraw(cls,amount): #getter
        if amount > cls.__my_balance:
            print("Insufficient balance")
        else:
            cls.__my_balance -= amount
            print(f"Withdrawn: {amount}. New Balance: {cls.__my_balance}")


My_Account.deposit(1000)
My_Account.deposit(2000)
My_Account.deposit(3000)

My_Account.withdraw(500)
My_Account.withdraw(200)
My_Account.withdraw(10000)