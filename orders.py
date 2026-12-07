def create_order(orders, order_id, customer, description, priority):

    # Check duplicate ID
    for order in orders:
        if order["id"] == order_id:
            print("Duplicate Order ID!")
            return

    # Validate customer
    if not customer.strip():
        print("Customer name cannot be empty!")
        return

    # Validate priority
    if priority not in ["High", "Medium", "Low"]:
        print("Invalid priority!")
        return

    order = {
        "id": order_id,
        "customer": customer,
        "description": description,
        "priority": priority,
        "status": "Open"
    }

    orders.append(order)
    print("Order created successfully!")


def list_orders(orders):

    if not orders:
        print("No work orders found.")
        return

    for order in orders:
        print("--------------------")
        print("Order ID:", order["id"])
        print("Customer:", order["customer"])
        print("Description:", order["description"])
        print("Priority:", order["priority"])
        print("Status:", order["status"])


def update_order(orders, order_id, new_priority):

    if new_priority not in ["High", "Medium", "Low"]:
        print("Invalid priority!")
        return

    for order in orders:
        if order["id"] == order_id:
            order["priority"] = new_priority
            print("Order updated successfully!")
            return

    print("Order not found!")


def close_order(orders, order_id):

    for order in orders:
        if order["id"] == order_id:
            order["status"] = "Closed"
            print("Order closed successfully!")
            return

    print("Order not found!")


def filter_by_status(orders, status):

    found = False

    for order in orders:
        if order["status"].lower() == status.lower():
            print(order)
            found = True

    if not found:
        print("No matching orders found.")