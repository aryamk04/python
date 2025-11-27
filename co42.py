class Bank:
    def __init__(self, acc_no, name, acc_type, bal):
        self.acc_no = acc_no
        self.name = name
        self.acc_type = acc_type
        self.bal = bal

    def deposit(self, amt):
        if amt <= 0:
            print("It should be a positive number")
        else:
            self.bal += amt
            print("Your current balance is", self.bal)

    def withdraw(self, amt):
        if amt <= 0:
            print("It should be a positive amount")
        elif amt > self.bal:
            print("Insufficient balance")
        else:
            self.bal -= amt
            print("Your current balance is", self.bal)

    def display(self):
        print(f"\nAccount Number: {self.acc_no}")
        print(f"Account Holder: {self.name}")
        print(f"Account Type: {self.acc_type}")
        print(f"Current Balance: {self.bal}")



no = int(input("Enter account number: "))
name = input("Enter your name: ")
acc_type = input("Enter account type: ")
bal = int(input("Enter your balance: "))

usr = Bank(no, name, acc_type, bal)


while True:
    print("\n1) DEPOSIT\n2) WITHDRAWAL\n3) ACCOUNT INFORMATION\n4) EXIT\n")
    opt = int(input("Enter your option: "))

    if opt == 1:
        amt = int(input("Enter deposit amount: "))
        usr.deposit(amt)

    elif opt == 2:
        amt = int(input("Enter withdrawal amount: "))
        usr.withdraw(amt)

    elif opt == 3:
        usr.display()

    elif opt == 4:
        print("Exiting...")
        exit(0)

    else:
        print("Invalid option")
