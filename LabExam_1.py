class Shop:
    def __init__(self, itemnm, qty, prc):
        self.itemname = itemnm
        self.quantity = int(qty)
        self.price = float(prc)

    def update_qty(self):
        new_qty = int(input("Enter new quantity: "))
        self.quantity = new_qty
        print("Quantity updated successfully.")

    def display_items(self):
        total_price = self.quantity * self.price
        print("\nItem Name:", self.itemname)
        print("Quantity:", self.quantity)
        print("Price:", self.price)
        print("Total Price:", total_price)

    def calculate_total_value(self):
        return self.quantity * self.price


items = []

while True:
    print("\nInventory Management System")
    print("1 - Add Item")
    print("2 - Update Quantity")
    print("3 - Display Items")
    print("4 - Calculate Total Inventory Value")
    print("5 - Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        itemnm = input("Enter item name: ")
        qty = input("Enter quantity: ")
        prc = input("Enter price: ")

        new_item = Shop(itemnm, qty, prc)
        items.append(new_item)

        print("Item added successfully.")

    elif choice == "2":
        if not items:
            print("No items available.")
        else:
            for i in range(len(items)):
                print(f"{i+1} - {items[i].itemname}")

            select = int(input("Select item number: "))
            if 1 <= select <= len(items):
                items[select-1].update_qty()
            else:
                print("Invalid selection.")

    elif choice == "3":
        if not items:
            print("No items available.")
        else:
            for item in items:
                item.display_items()

    elif choice == "4":
        total_inventory = 0

        for item in items:
            item_total = item.calculate_total_value()
            print("\nItem Name:", item.itemname)
            print("Total Price:", item_total)
            total_inventory += item_total

        print("\nTotal Inventory Value:", total_inventory)


    elif choice == "5":
        print("Exiting system...")
        break
    
    else:
        print("Invalid Choice")
