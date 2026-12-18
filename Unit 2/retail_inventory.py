# Split the program into a custom helper module
# ( billing_
# utils.py) and a main driver script importing
# both your module and standard libraries ( math,
# datetime). Maintain store inventory in nested dictionaries
# ( code: {name, price, stock}), manage cart items in a
# list, use set operations to track unique purchased
# categories and compare against promotional items, apply
# tiered discounts/GST, and print a timestamped invoice.



import math
import datetime

# Inventory
inventory = {
    "P101": {"name": "Laptop", "price": 45000, "stock": 5, "category": "Electronics"},
    "P102": {"name": "Mouse", "price": 500, "stock": 10, "category": "Accessories"},
    "P103": {"name": "Keyboard", "price": 1200, "stock": 8, "category": "Accessories"},
    "P104": {"name": "Headphone", "price": 2000, "stock": 6, "category": "Electronics"}
}

cart = []
promo = {"P102", "P103"}
def add_cart(code, qty):
    if code in inventory and 0 < qty <= inventory[code]["stock"]:
        item = inventory[code]
        cart.append({
            "code": code,
            "name": item["name"],
            "price": item["price"],
            "qty": qty,
            "category": item["category"]
        })
        item["stock"] -= qty
        print("Item added!")
    else:
        print("Invalid code or stock!")


def discount(amount):
    if amount >= 5000:
        return amount * 0.15
    elif amount >= 2000:
        return amount * 0.10
    elif amount >= 1000:
        return amount * 0.05
    else:
        return 0


def invoice():
    total = 0
    categories = set()
    purchased = set()

    print("\n------- INVOICE -------")
    print(datetime.datetime.now())

    for item in cart:
        amount = item["price"] * item["qty"]
        total += amount
        categories.add(item["category"])
        purchased.add(item["code"])
        print(item["name"], "x", item["qty"], "=", amount)

    disc = discount(total)
    gst = (total - disc) * 18 / 100

    print("-----------------------")
    print("Subtotal:", total)
    print("Discount:", disc)
    print("GST:", gst)
    print("Final Amount:", round(total - disc + gst, 2))
    print("Categories:", categories)
    print("Promo Purchased:", purchased & promo)
    print("Promo Remaining:", promo - purchased)
    print("-----------------------")


# Main Menu
while True:
    print("\n1. View Inventory")
    print("2. Add to Cart")
    print("3. Generate Invoice")
    print("4. Exit")

    try:
        ch = int(input("Enter choice: "))
    except ValueError:
        print("Enter a valid number!")
        continue

    if ch == 1:
        for code, item in inventory.items():
            print(code, item)

    elif ch == 2:
        code = input("Enter product code: ")
        try:
            qty = int(input("Enter quantity: "))
            add_cart(code, qty)
        except ValueError:
            print("Invalid quantity!")

    elif ch == 3:
        if cart:
            invoice()
            cart.clear()
        else:
            print("Cart is empty!")

    elif ch == 4:
        print("Thank you!")
        break

    else:
        print("Invalid choice!")
