# Simple Inventory System

inventory = {}

while True:
    print("\n1. Add Item")
    print("2. View Inventory")
    print("3. Update Item")
    print("4. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        item = input("Enter item name: ")
        quantity = int(input("Enter quantity: "))
        inventory[item] = quantity
        print("Item added")

    elif choice == "2":
        print("Inventory:")
        for item, quantity in inventory.items():
            print(item, ":", quantity)

    elif choice == "3":
        item = input("Enter item name to update: ")
        if item in inventory:
            quantity = int(input("Enter new quantity: "))
            inventory[item] = quantity
            print("Item updated")
        else:
            print("Item not found")

    elif choice == "4":
        print("Exiting...")
        break

    else:
        print("Invalid option")