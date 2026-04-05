# part2_order_system.py

import copy

# ==============================
# TASK 1: MENU
# ==============================

def task1(menu):
    print("\n--- TASK 1: MENU ---")

    categories = set()

    for item in menu.values():
        categories.add(item["category"])

    for cat in categories:
        print(f"\n{cat}")
        for name, details in menu.items():
            if details["category"] == cat:
                status = "Available" if details["available"] else "Unavailable"
                print(f"{name} - ₹{details['price']} [{status}]")

    print("\nMenu Summary")
    print("Total items:", len(menu))

    available = 0
    for item in menu.values():
        if item["available"]:
            available += 1
    print("Available items:", available)

    # most expensive
    max_item = max(menu.items(), key=lambda x: x[1]["price"])
    print("Most expensive:", max_item[0], max_item[1]["price"])


# ==============================
# TASK 2: CART
# ==============================

def task2(menu):
    print("\n--- TASK 2: CART ---")

    cart = []

    def add_item(name, qty):
        if name not in menu:
            print("Item not found")
            return
        if not menu[name]["available"]:
            print("Item unavailable")
            return

        cart.append({"name": name, "qty": qty, "price": menu[name]["price"]})
        print(f"Added {name}")

    def show_cart():
        print("\nCart:")
        total = 0
        for item in cart:
            line = item["qty"] * item["price"]
            total += line
            print(item["name"], "x", item["qty"], "=", line)
        print("Total:", total)

    add_item("Paneer Tikka", 2)
    add_item("Ice Cream", 1)  # unavailable
    add_item("Dal Tadka", 1)

    show_cart()


# ==============================
# TASK 3: INVENTORY + DEEP COPY
# ==============================

def task3():
    print("\n--- TASK 3: INVENTORY (DEEP COPY) ---")

    original_inventory = {
        "Paneer Tikka": {"stock": 10},
        "Dal Tadka": {"stock": 5}
    }

    # deep copy
    copied_inventory = copy.deepcopy(original_inventory)

    # modify copied
    copied_inventory["Paneer Tikka"]["stock"] -= 5

    print("Original Inventory:", original_inventory)
    print("Copied Inventory  :", copied_inventory)

    print("\nObservation:")
    print("Original is unchanged -> deep copy works")


# ==============================
# TASK 4: SALES ANALYSIS
# ==============================

def task4():
    print("\n--- TASK 4: SALES ---")

    sales_log = {
        "2026-04-01": [{"items": ["Paneer Tikka"], "total": 200}],
        "2026-04-02": [{"items": ["Dal Tadka", "Paneer Tikka"], "total": 400}],
    }

    # revenue per day
    for date, orders in sales_log.items():
        total = 0
        for order in orders:
            total += order["total"]
        print(date, "->", total)

    # best day
    best_day = max(sales_log.items(), key=lambda x: sum(o["total"] for o in x[1]))
    print("Best Day:", best_day[0])

    # most ordered item
    count = {}

    for orders in sales_log.values():
        for order in orders:
            for item in order["items"]:
                count[item] = count.get(item, 0) + 1

    most = max(count.items(), key=lambda x: x[1])
    print("Most Ordered Item:", most[0])


# ==============================
# MAIN
# ==============================

def main():
    menu = {
        "Paneer Tikka": {"category": "Starters", "price": 180, "available": True},
        "Chicken Wings": {"category": "Starters", "price": 220, "available": False},
        "Dal Tadka": {"category": "Mains", "price": 180, "available": True},
        "Ice Cream": {"category": "Desserts", "price": 110, "available": False},
    }

    task1(menu)
    task2(menu)
    task3()
    task4()


main()