"""
Campus Café — Phase 3, Part A: Main program.
This file should be SHORT — the work happens in cafe_functions.py.
"""

# TODO 1: import cafe_functions with the alias cf
# TODO 2: also import display_menu directly with  from ... import ...

menu = {
    "espresso":    {"price": 3.00, "category": "drink"},
    "latte":       {"price": 4.75, "category": "drink"},
    "drip coffee": {"price": 2.50, "category": "drink"},
    "chai tea":    {"price": 4.25, "category": "drink"},
    "bagel":       {"price": 3.25, "category": "food"},
    "croissant":   {"price": 3.75, "category": "food"},
}

# TODO 3: display the menu (use the default title)

# TODO 4: create customer = cf.build_customer("guest", "user", student=False)

# TODO 5: the ordering loop — use while True and break when they type
#         'done'. Use cf.get_quantity() and cf.add_to_cart(... qty=qty)

# TODO 6: if the cart is empty print a message; otherwise ask if they are a
#         student, call prepare_items (pass a COPY: list(cart.keys())),
#         then get_discount_rate, calculate_subtotal, calculate_totals,
#         and print_receipt.

# TODO 7: *args demo — print cf.quick_order("latte", "bagel", "latte")
