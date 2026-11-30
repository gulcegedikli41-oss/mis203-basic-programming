inventory = {
    "P101": {"name": "Notebook", "price": 45.0, "stock": 12},
    "P102": {"name": "Pen", "price": 15.5, "stock": 30},
    "P103": {"name": "Backpack", "price": 450.0, "stock": 4},
}
def show_stock(inv):
    print("\n--- Current Stock ---")
    for code, item in inv.items():
        print(f"{code} | {item['name']} | Price: {item['price']:.2f} | Stock: {item['stock']}")

def sell_item(inv):
    code = input("Product code: ").strip().upper()
    if code not in inv:
        print("Error: Product not found.")
        return 0.0

    try:
        qty = int(input("Quantity to sell: ").strip())
    except ValueError:
        print("Error: Please enter a valid whole number.")
        return 0.0

    if qty <= 0:
        print("Error: Quantity must be positive.")
        return 0.0

    if qty > inv[code]["stock"]:
        print(f"Error: Not enough stock. Available: {inv[code]['stock']}")
        return 0.0

    inv[code]["stock"] -= qty
    sale_total = qty * inv[code]["price"]
    print(f"Sold {qty} x {inv[code]['name']} for {sale_total:.2f}.")
    return sale_total

def restock_item(inv):
    code = input("Product code: ").strip().upper()
    if code not in inv:
        print("Error: Product not found.")
        return

    try:
        qty = int(input("Quantity to add: ").strip())
    except ValueError:
        print("Error: Please enter a valid whole number.")
        return

    if qty <= 0:
        print("Error: Quantity must be positive.")
        return

    inv[code]["stock"] += qty
    print(f"Restocked {inv[code]['name']}. New stock: {inv[code]['stock']}")


def print_report(inv, total_revenue):
    total_products = len(inv)
    total_units = 0
    total_inventory_value = 0.0
    low_stock = []

    for code, item in inv.items():
        total_units += item["stock"]
        total_inventory_value += item["price"] * item["stock"]
        if item["stock"] <= 5:
            low_stock.append(f"{code} ({item['name']}: {item['stock']})")

    print("\n--- Inventory Report ---")
    print(f"Product types: {total_products}")
    print(f"Total units in stock: {total_units}")
    print(f"Total inventory value: {total_inventory_value:.2f}")
    print(f"Total sales revenue: {total_revenue:.2f}")
    if low_stock:
        print("Low stock items:", ", ".join(low_stock))

def main():
    total_revenue = 0.0
    print("Inventory Desk started.")

    while True:
        print("\nCommands: show | sell | restock | report | quit")
        command = input("Enter command: ").strip().lower()

        if command == "show":
            show_stock(inventory)
        elif command == "sell":
            total_revenue += sell_item(inventory)
        elif command == "restock":
            restock_item(inventory)
        elif command == "report":
            print_report(inventory, total_revenue)
        elif command in ("quit", "exit"):
            print("Exiting Inventory Desk.")
            break
        else:
            print("Unknown command. Please try again.")

if __name__ == "__main__":
    main()