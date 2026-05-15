# Python Mini Project: Cafe Management System
menu = {
    1: {'name': 'pizza','price': 150,'qty': 5},
    2: {'name': 'pop corn','price': 100,'qty': 5},
    3: {'name': 'egg puff','price': 30,'qty': 5},
    4: {'name': 'burger','price': 100,'qty': 5},
    5: {'name': 'salad','price': 50,'qty': 5}
}

print("=" * 60)
print("                 WELCOME TO KAKA CAFE")
print("=" * 60)

print("MENU CARD")
print("-" * 60)
print("1. Pizza      - ₹150")
print("2. Pop Corn   - ₹100")
print("3. Egg Puff   - ₹30")
print("4. Burger     - ₹100")
print("5. Salad      - ₹50")
print("-" * 60)

# Grand total of all items
order_total = 0

# List to store purchased items for bill printing
bill_items = []

# Ordering loop
while True:
    order_item = int(input("Enter your item number from menu: "))

    if order_item in menu:
        # Check stock availability
        if menu[order_item]['qty'] > 0:
            print(menu[order_item])

            # Quantity required by customer
            c = int(input("Enter quantity you want: "))

            # Allow purchase if stock is sufficient
            if menu[order_item]['qty'] >= c:
                # Reduce stock
                menu[order_item]['qty'] -= c

                # Unit price
                unit_price = menu[order_item]['price']

                # Total for this item
                item_total = unit_price * c

                # Add to overall bill total
                order_total += item_total

                # Save item details for final bill
                bill_items.append({
                    "name": menu[order_item]['name'],
                    "qty": c,
                    "price": unit_price,
                    "total": item_total
                })

                print(f"{c} {menu[order_item]['name']}(s) added to cart.")
                print(f"Current bill total: ₹{order_total}")

            else:
                print("Requested quantity not available.")

        else:
            print(f"{menu[order_item]['name']} is currently unavailable!")

    else:
        print("Sorry, we don't have that item!")

    #if customer wants more items
    another = input("Do you want another product? (y/n): ").lower()

    if another != "y":
        break

# ---------------- FINAL BILL ----------------
print("\n" + "=" * 60)
print("                     KAKA CAFE")
print("=" * 60)

print(f"{'Item Name':<20}{'Qty':<10}{'Price':<10}{'Total':<10}")
print("-" * 60)

for item in bill_items:
    print(
        f"{item['name']:<20}"
        f"{item['qty']:<10}"
        f"{item['price']:<10}"
        f"{item['total']:<10}"
    )

print("-" * 60)
print(f"{'Grand Total':<40}₹{order_total}")
print("=" * 60)

print("            Thank you for visiting our cafe!")
print("=" * 60)