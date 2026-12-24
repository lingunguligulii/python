import random
import string
import math
from datetime import date, timedelta


def generate_id(prefix="BK"):
    code = ''.join(random.choices(string.ascii_uppercase + string.digits, k=6))
    return f"{prefix}-{code}"


def calculate_price(unit_price, quantity, discount_percent=0, tax_percent=0):
    subtotal = unit_price * quantity
    discount = subtotal * (discount_percent / 100)
    after_discount = subtotal - discount
    tax = after_discount * (tax_percent / 100)

    total = math.ceil((after_discount + tax) * 100) / 100
    return subtotal, discount, tax, total


def calculate_delivery_date(days_from_today):
    if days_from_today < 0:
        raise ValueError("Days from today cannot be negative.")
    return date.today() + timedelta(days=days_from_today)


def format_event_date(year, month, day):
    return date(year, month, day)