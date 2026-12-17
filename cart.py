import os

API_KEY = os.getenv("API_KEY")


def calculate_total(cart):
    total = 0
    for item in cart:
        if "price" not in item or "qty" not in item:
            continue
        if item["price"] < 0 or item["qty"] < 0:
            raise ValueError("price และ qty ต้องไม่ติดลบ")
        total += item["price"] * item["qty"]
    return total


def average_price(cart):
    if not cart:
        return 0
    return calculate_total(cart) / len(cart)



