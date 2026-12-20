# ==============================================================================
# Name            : Manjeet Kumar
# ERP / Roll No   : RU-25-11746
# Unit            : Unit 2 - Python Collections, Modules & Functions
# Question Number : 2.1 - Modular Retail Inventory & Billing System (Helper Module)
# ==============================================================================

"""Helper functions for inventory management, cart updates, discounts, and GST."""

import math


def create_inventory() -> dict:
    """Return initial store inventory as a nested dictionary."""
    return {
        "P101": {"name": "Wireless Mouse", "category": "Electronics", "price": 799.0, "stock": 15},
        "P102": {"name": "Mechanical Keyboard", "category": "Electronics", "price": 2499.0, "stock": 8},
        "P201": {"name": "Python Handbook", "category": "Books", "price": 550.0, "stock": 20},
        "P202": {"name": "Data Science Guide", "category": "Books", "price": 699.0, "stock": 12},
        "P301": {"name": "Insulated Bottle", "category": "Lifestyle", "price": 450.0, "stock": 25},
        "P302": {"name": "Laptop Backpack", "category": "Accessories", "price": 1499.0, "stock": 10},
    }


def add_to_cart(inventory: dict, cart: list, code: str, qty: int) -> bool:
    """Validate stock, deduct from inventory, and append item to cart list."""
    code = code.upper()
    if code not in inventory:
        print(f"Product code '{code}' not found.")
        return False
    if qty <= 0:
        print("Quantity must be greater than zero.")
        return False
    if inventory[code]["stock"] < qty:
        print(f"Insufficient stock for {inventory[code]['name']} (available: {inventory[code]['stock']}).")
        return False

    inventory[code]["stock"] -= qty
    cart.append({
        "code": code,
        "name": inventory[code]["name"],
        "category": inventory[code]["category"],
        "unit_price": inventory[code]["price"],
        "qty": qty,
        "line_total": inventory[code]["price"] * qty,
    })
    return True


def analyze_categories(cart: list, promo_categories: set) -> tuple:
    """Use set operations to compare purchased categories against promotional categories."""
    purchased = {item["category"] for item in cart}
    matched_promos = purchased & promo_categories
    unmatched_promos = promo_categories - purchased
    return purchased, matched_promos, unmatched_promos


def calculate_bill(cart: list, gst_rate: float = 0.18) -> dict:
    """Compute subtotal, tiered discount, GST, and rounded grand total using math."""
    subtotal = sum(item["line_total"] for item in cart)
    if subtotal >= 3000:
        discount_rate = 0.15
    elif subtotal >= 1500:
        discount_rate = 0.10
    elif subtotal >= 500:
        discount_rate = 0.05
    else:
        discount_rate = 0.0

    discount_amount = round(subtotal * discount_rate, 2)
    taxable_amount = subtotal - discount_amount
    gst_amount = round(taxable_amount * gst_rate, 2)
    grand_total = math.ceil(taxable_amount + gst_amount)

    return {
        "subtotal": round(subtotal, 2),
        "discount_rate": discount_rate * 100,
        "discount_amount": discount_amount,
        "taxable_amount": round(taxable_amount, 2),
        "gst_amount": gst_amount,
        "grand_total": grand_total,
    }
