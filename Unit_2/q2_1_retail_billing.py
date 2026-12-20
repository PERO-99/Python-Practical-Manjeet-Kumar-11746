# ==============================================================================
# Name            : Manjeet Kumar
# ERP / Roll No   : RU-25-11746
# Unit            : Unit 2 - Python Collections, Modules & Functions
# Question Number : 2.1 - Modular Retail Inventory & Billing System
# ==============================================================================

"""Main driver script for Retail Inventory & Billing System."""

import datetime
import math
import billing_utils


def display_inventory(inventory: dict) -> None:
    """Print available products in a formatted table."""
    print("\n--- Store Inventory ---")
    print(f"{'Code':<6} {'Product':<22} {'Category':<13} {'Price':>8} {'Stock':>6}")
    print("-" * 59)
    for code, info in inventory.items():
        print(f"{code:<6} {info['name']:<22} {info['category']:<13} {info['price']:>8.2f} {info['stock']:>6}")


def print_invoice(cart: list, bill: dict, cat_info: tuple) -> None:
    """Print a timestamped retail invoice."""
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    purchased, matched_promos, unmatched_promos = cat_info

    print("\n====================================================")
    print("                RETAIL TAX INVOICE                  ")
    print("  Student: Manjeet Kumar | ERP: RU-25-11746         ")
    print(f"  Date/Time: {timestamp}                    ")
    print("====================================================")
    print(f"{'Item':<22} {'Qty':>4} {'Rate':>9} {'Total':>11}")
    print("-" * 52)
    for item in cart:
        print(f"{item['name']:<22} {item['qty']:>4} {item['unit_price']:>9.2f} {item['line_total']:>11.2f}")
    print("-" * 52)
    print(f"Subtotal               : Rs. {bill['subtotal']:.2f}")
    print(f"Discount ({bill['discount_rate']:.0f}%)         : -Rs. {bill['discount_amount']:.2f}")
    print(f"Taxable Amount         : Rs. {bill['taxable_amount']:.2f}")
    print(f"GST (18%)              : Rs. {bill['gst_amount']:.2f}")
    print(f"Grand Total (ceil)     : Rs. {bill['grand_total']} (sqrt check: {math.sqrt(bill['grand_total']):.2f})")
    print("-" * 52)
    print(f"Purchased Categories   : {sorted(purchased)}")
    print(f"Promo Categories Hit   : {sorted(matched_promos)}")
    print(f"Missed Promo Categories: {sorted(unmatched_promos)}")
    print("====================================================")


def main() -> None:
    inventory = billing_utils.create_inventory()
    promo_categories = {"Electronics", "Books", "Gaming"}
    cart = []

    print("==========================================")
    print("  Unit 2 | Q2.1 Retail Inventory & Billing")
    print("  Manjeet Kumar | ERP: RU-25-11746        ")
    print("==========================================")

    display_inventory(inventory)

    while True:
        code = input("\nEnter product code to add (or 'done' to checkout): ").strip()
        if code.lower() == "done":
            break
        try:
            qty = int(input("Enter quantity: ").strip())
        except ValueError:
            print("Invalid quantity. Enter an integer.")
            continue
        billing_utils.add_to_cart(inventory, cart, code, qty)

    if not cart:
        print("Cart is empty. Adding sample items for demonstration...")
        billing_utils.add_to_cart(inventory, cart, "P102", 1)
        billing_utils.add_to_cart(inventory, cart, "P201", 2)

    bill = billing_utils.calculate_bill(cart)
    cat_info = billing_utils.analyze_categories(cart, promo_categories)
    print_invoice(cart, bill, cat_info)


if __name__ == "__main__":
    main()
