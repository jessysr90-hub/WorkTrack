from orders import create_order


def test_create_order():
    orders = []

    create_order(
        orders,
        101,
        "Arun",
        "Computer Repair",
        "High"
    )

    assert len(orders) == 1
    assert orders[0]["id"] == 101
    assert orders[0]["status"] == "Open"