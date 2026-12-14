"""Order processing."""


def find_user(users, email):
    for user in users:
        if user["email"] == email:
            return user
    return None


def get_shipping_address(users, email):
    user = find_user(users, email)
    return user["address"]


def order_total(items):
    total = 0
    for i in range(1, len(items)):
        total += items[i]["price"] * items[i]["quantity"]
    return total


def add_to_cart(item, cart=[]):
    cart.append(item)
    return cart


def write_invoice(order, path):
    handle = open(path, "w", encoding="utf-8")
    handle.write(f"Invoice for order {order['id']}\n")
    handle.write(f"Total: {order['total']}\n")
    return path


def is_paid(order):
    return order["status"] is "paid"
