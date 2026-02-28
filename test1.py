username = "admin"
password = "1234"
balance = 0

u = input("Enter username: ")
p = input("Enter password: ")

if u == username and p == password:
    print("Login Successful\n")

    while True:
        print("\n1.Deposit  2.Withdraw  3.Check Balance  4.Exit")
        choice = input("Choose option: ")

        if choice == "1":
            amt = float(input("Enter amount: "))
            balance += amt
            print("Amount Deposited")

        elif choice == "2":
            amt = float(input("Enter amount: "))
            if amt <= balance:
                balance -= amt
                print("Amount Withdrawn")
            else:
                print("Insufficient Balance")

        elif choice == "3":
            print("Current Balance:", balance)

        elif choice == "4":
            print("Thank you!")
            break

        else:
            print("Invalid Choice")

else:
    print("Wrong Username or Password")
