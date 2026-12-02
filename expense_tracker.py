
# PYTHON EXPENSE TRACKER USING DICTIONARY

expenses = []

while True:

    print("\n===== EXPENSE TRACKER =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expenses")
    print("4. Search Expense")
    print("5. Delete Expense")
    print("6. Exit")

    choice = input("Enter your choice: ")

    # ADD EXPENSE
    if choice == "1":

        name = input("Enter expense name: ")
        amount = float(input("Enter amount: "))
        category = input("Enter category: ")

        expense = {
            "name": name,
            "amount": amount,
            "category": category
        }

        expenses.append(expense)

        print("Expense added successfully!")

    # VIEW EXPENSES
    elif choice == "2":

        if len(expenses) == 0:
            print("No expenses found!")

        else:
            print("\n----- EXPENSE DETAILS -----")

            for i in range(len(expenses)):

                print("\nExpense ID:", i + 1)
                print("Name:", expenses[i]["name"])
                print("Amount: Rs.", expenses[i]["amount"])
                print("Category:", expenses[i]["category"])

    # TOTAL EXPENSES
    elif choice == "3":

        total = 0

        for expense in expenses:
            total = total + expense["amount"]

        print("Total Expenses: Rs.", total)

    # SEARCH EXPENSE
    elif choice == "4":

        search = input("Enter category to search: ")

        found = False

        for expense in expenses:

            if expense["category"].lower() == search.lower():

                print("Name:", expense["name"])
                print("Amount: Rs.", expense["amount"])
                print("Category:", expense["category"])

                found = True

        if found == False:
            print("Expense not found!")

    # DELETE EXPENSE
    elif choice == "5":

        if len(expenses) == 0:
            print("No expenses to delete!")

        else:

            for i in range(len(expenses)):
                print(i + 1, expenses[i]["name"],
                      "Rs.", expenses[i]["amount"])

            delete_id = int(input("Enter expense ID to delete: "))

            if delete_id >= 1 and delete_id <= len(expenses):

                expenses.pop(delete_id - 1)

                print("Expense deleted successfully!")

            else:
                print("Invalid expense ID!")

    # EXIT
    elif choice == "6":

        print("Thank you for using Expense Tracker!")
        break

    else:
        print("Invalid choice! Try again.")
