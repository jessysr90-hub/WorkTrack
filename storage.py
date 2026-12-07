
import json

def save_orders(orders):
    with open("orders.json", "w") as file:
        json.dump(orders, file, indent=4)

    print("Orders saved successfully!")

def load_orders():
    try:
        with open("orders.json", "r") as file:
            return json.load(file)

    except (FileNotFoundError, json.JSONDecodeError):
        return []