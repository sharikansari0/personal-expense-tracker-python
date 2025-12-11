expenseslist = []   # list of all expenses in dictionary form

print("\n===============================")
print("   💰 WELCOME TO EXPENSE TRACKER 💰")
print("===============================\n")

while True:

    # 📌 Menu Options
    print("🔹 1. Add Expense")
    print("🔹 2. View All Expenses")
    print("🔹 3. View Total Expense Amount")
    print("🔹 4. Exit")
    print("--------------------------------------")

    choice = int(input("👉 Enter your choice (1–4): "))

    # ➕ Add Expense
    if choice == 1:
        print("\n📌 Add New Expense")
        date = input("📅 Enter expense date (DD/MM/YYYY): ")
        category = input("🏷️ Enter type/category of expense: ")
        description = input("📝 Enter short description: ")
        amount = float(input("💵 Enter amount: "))

        # storing expense in dictionary
        expense = {
            "date": date,
            "category": category,
            "description": description,
            "amount": amount
        }

        expenseslist.append(expense)
        print("\n✅ Expense added successfully!\n")

    # 📋 View All Expenses
    elif choice == 2:
        print("\n📋 Your Expenses\n------------------------------")

        if len(expenseslist) == 0:
            print("⚠️ No expenses found! Please add at least one expense.\n")
        else:
            count = 1
            for e in expenseslist:
                print(f"{count}. 📅 {e['date']} | 🏷️ {e['category']} | 📝 {e['description']} | 💵 {e['amount']}")
                count += 1
            print()

    # 💵 View Total Expense Amount
    elif choice == 3:
        print("\n💵 Total Expenses")
        print("------------------------------")

        total = 0
        for e in expenseslist:
            total += e["amount"]

        print(f"💰 Your total expense amount is: **{total}**\n")

    # ❌ Exit Program
    elif choice == 4:
        print("\n🙏 THANK YOU for using the Expense Tracker!")
        print("👋 Goodbye!\n")
        break

    # ❗Invalid Input
    else:
        print("\n⚠️ Invalid choice! Please enter a number between 1 and 4.\n")

        