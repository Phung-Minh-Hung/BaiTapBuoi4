class BankAccount:
    def __init__(self, acc_num, balance):
        self.__acc_num = acc_num
        self.__balance = balance
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"đã nạp{amount}")
    def withdraw(self,amount):
        if amount <= self.__balance:
            self.__balance -= amount
            print(f"đã rút{amount}")
        else:
            print("không đủ số dư")
    def get_balance(self):
        return self.__balance
acc = BankAccount("03323MBB",1000000)
acc.deposit(20000000)
acc.withdraw(3000000)
print(f"Số dư tài khoản là:{acc.get_balance()}")