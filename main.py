from finance import Finance

finance = Finance()

while True:
    print("\n1 Add Debtor")
    print("2 Add Creditor")
    print("3 Add Revenue")
    print("4 Add Expense")
    print("5 Show Profit")
    print("6 Show Overdue Debtors")
    print("0 Exit")

    choice = input("Choose: ")

    if choice == "1":
        name = input("Name: ")
        try:
            amount = float(input("Amount: "))
            date = input("Date YYYY-MM-DD: ")
            finance.add_debtor(name, amount, date)
        except:
            print("Invalid input")

    elif choice == "2":
        name = input("Name: ")
        amount = float(input("Amount: "))
        finance.add_creditor(name, amount)

    elif choice == "3":
        finance.revenue.append(float(input("Revenue: ")))

    elif choice == "4":
        finance.expenses.append(float(input("Expense: ")))

    elif choice == "5":
        print("Profit:", finance.profit())

    elif choice == "6":
        for d in finance.overdue_debtors():
            print(d)

    elif choice == "0":
        break
