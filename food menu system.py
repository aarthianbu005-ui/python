# FOOD ORDERING SYSTEM

menu = {
    1: ("Pizza", 150),
    2: ("Burger", 100),
    3: ("French Fries", 80),
    4: ("Sandwich", 70),
    5: ("Pasta", 120),
    6: ("Fried Rice", 130),
    7: ("Chicken Biriyani", 180),
    8: ("Ice Cream", 60),
    9: ("Soft Drink", 40)
}

order = {}


def show_menu():
    print("\n========== FOOD MENU ==========")

    for item_id, details in menu.items():
        print(f"{item_id}. {details[0]:20} ₹{details[1]}")

    print("===============================")


def place_order():
    show_menu()

    item_id = int(input("Enter item number: "))

    if item_id in menu:
        quantity = int(input("Enter quantity: "))

        if quantity > 0:
            if item_id in order:
                order[item_id] += quantity
            else:
                order[item_id] = quantity

            print("✅ Item added to order!")
        else:
            print("❌ Quantity must be greater than 0.")

    else:
        print("❌ Invalid item number.")


def view_order():
    if not order:
        print("\n🛒 Your order is empty.")
        return

    print("\n========== YOUR ORDER ==========")

    subtotal = 0

    for item_id, quantity in order.items():
        item_name, price = menu[item_id]
        total = price * quantity
        subtotal += total

        print(f"{item_name:20} {quantity:3} x ₹{price} = ₹{total}")

    print("--------------------------------")
    print(f"Subtotal: ₹{subtotal}")


def change_quantity():
    if not order:
        print("\n🛒 Your order is empty.")
        return

    view_order()

    item_id = int(input("\nEnter item number to change quantity: "))

    if item_id in order:
        new_quantity = int(input("Enter new quantity: "))

        if new_quantity > 0:
            order[item_id] = new_quantity
            print("✅ Quantity updated!")
        else:
            print("❌ Invalid quantity.")

    else:
        print("❌ Item is not in your order.")


def remove_item():
    if not order:
        print("\n🛒 Your order is empty.")
        return

    view_order()

    item_id = int(input("\nEnter item number to remove: "))

    if item_id in order:
        del order[item_id]
        print("✅ Item removed from order.")
    else:
        print("❌ Item is not in your order.")


def generate_bill():
    if not order:
        print("\n🛒 Your order is empty.")
        return

    print("\n======================================")
    print("              FINAL BILL")
    print("======================================")

    subtotal = 0

    for item_id, quantity in order.items():
        item_name, price = menu[item_id]
        total = price * quantity
        subtotal += total

        print(f"{item_name:20} {quantity:3}   ₹{total}")

    gst = subtotal * 0.05
    total_bill = subtotal + gst

    print("--------------------------------------")
    print(f"Subtotal:                    ₹{subtotal:.2f}")
    print(f"GST (5%):                     ₹{gst:.2f}")
    print("--------------------------------------")
    print(f"TOTAL BILL:                  ₹{total_bill:.2f}")
    print("======================================")
    print("       Thank you! Visit Again 😊")
    print("======================================")


# Main Program

while True:

    print("\n====== FOOD ORDERING SYSTEM ======")
    print("1. View Food Menu")
    print("2. Place Order")
    print("3. View Current Order")
    print("4. Change Quantity")
    print("5. Remove Item")
    print("6. Generate Final Bill")
    print("7. Exit")
    print("==================================")

    choice = input("Enter your choice: ")

    if choice == "1":
        show_menu()

    elif choice == "2":
        place_order()

    elif choice == "3":
        view_order()

    elif choice == "4":
        change_quantity()

    elif choice == "5":
        remove_item()

    elif choice == "6":
        generate_bill()

    elif choice == "7":
        print("Thank you! 👋")
        break

    else:
        print("❌ Invalid choice. Please try again.")
