def count_by_status(orders):

    status_count = {}

    for order in orders:
        status = order["status"]

        status_count[status] = status_count.get(status, 0) + 1

    return status_count


from datetime import date

def find_overdue_orders(orders):

    today = date.today()

    overdue = []

    for order in orders:

        due_date = date.fromisoformat(order["due_date"])

        if due_date < today and order["status"] != "Closed":
            overdue.append(order)

    return overdue