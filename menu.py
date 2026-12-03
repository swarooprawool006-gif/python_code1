menu = {
    1: ["Vada Pav", 20],
    2: ["Samosa", 20],
    3: ["Bhel", 35],
    4: ["Cold coco", 30]
}

print("MENU")
for item_id, details in menu.items():
    print(f"{item_id}. {details[0]} - ₹{details[1]}")
print("0. Finish & Print Bill")

bill = 0
order_summary = []

while True:
    try:
        menu_id = int(input("\nEnter Menu ID to buy (0 to finish): "))

        if menu_id == 0:
            break

        if menu_id not in menu:
            print("Invalid Menu ID! Please select a valid item from the menu.")
            continue

        qty = int(input(f"Enter quantity for {menu[menu_id][0]}: "))
        if qty <= 0:
            print("Quantity must be at least 1.")
            continue

        item_name, price = menu[menu_id]
        cost = price * qty
        bill += cost
        order_summary.append((item_name, qty, cost))
        print(f"Added: {qty} x {item_name} (₹{cost})")

    except ValueError:
        print("Invalid input! Please enter numbers only.")

print("FINAL BILL :")
if not order_summary:
    print("No items ordered.")
else:
    for item_name, qty, cost in order_summary:
        print(f"{item_name} x {qty} = ₹{cost}")
    print("-" * 20)
    print(f"Total Bill: ₹{bill}")