class Account:
    def __init__(self, balance, acc_no):
        self.balance = balance
        self.acc= acc_no
    
    #debit method
    def debit(self, amount):
        self.balance -= amount
        print("Rs.", amount, "was debited")
        print("Remaining Amount : ", self.get_balance())

    #Crebit method
    def credit(self, amount):
        self.balance += amount
        print("Rs.", amount, "was Credited")
        print("Remaining Amount : ", self.get_balance())

    #remaining balance
    def get_balance(self):
        return self.balance

acc1 = Account(1972, 6876876)
acc1.debit(500)
acc1.credit(4000)

