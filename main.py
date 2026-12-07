print("WELCOME TO WORK ORDER TRACKER")
print("1.Create order")
print("2.list orders")
print("3.Update orders")
print("4.Close order")
print("5.Exit")


from orders import (
    create_order,
    list_orders,
    update_order,
    close_order
)

from storage import save_orders, load_orders

orders = load_orders()

while True:

    print("\n--- WORK ORDER TRACKER ---")
    print("1. Create Order")
    print("2. List Orders")
    print("3. Update Order")
    print("4. Close Order")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        order_id = int(input("Enter ID: "))
        customer = input("Customer name: ")
        description = input("Description: ")
        priority = input("Priority: ")

        create_order(
            orders, order_id, customer, description, priority
        )
        save_orders(orders)

    elif choice == "2":
        list_orders(orders)

    elif choice == "3":
        order_id = int(input("Enter ID: "))
        priority = input("Enter new priority: ")

        update_order(orders, order_id, priority)
        save_orders(orders)

    elif choice == "4":
        order_id = int(input("Enter ID: "))

        close_order(orders, order_id)
        save_orders(orders)

    elif choice == "5":
        save_orders(orders)
        print("Thank you!")
        break

    else:
        print("Invalid choice!") 
        