"""
Campus Café — Phase 3, Part A: Main program.
This file should be SHORT — the work happens in cafe_functions.py.
"""

#import cafe_functions with the alias cf
import cafe_functions as cf
#also import display_menu directly with  from ... import ...
from cafe_functions import display_menu

menu = {
    "espresso":    {"price": 3.00, "category": "drink"},
    "latte":       {"price": 4.75, "category": "drink"},
    "drip coffee": {"price": 2.50, "category": "drink"},
    "chai tea":    {"price": 4.25, "category": "drink"},
    "bagel":       {"price": 3.25, "category": "food"},
    "croissant":   {"price": 3.75, "category": "food"},
}

#display the menu (use the default title)
display_menu(menu)

#create customer = cf.build_customer("guest", "user", student=False)
customer = cf.build_customer("guest", "user", student=False)

#the ordering loop — use while True and break when they type
#         'done'. Use cf.get_quantity() and cf.add_to_cart(... qty=qty)
cart={}
item_count = 0
while True:
    item = input("What would you like? (type 'done' to finish): ")
    if item == 'done':
        break
    item = item.lower().strip()
    if item not in menu.keys():
        print(f"Sorry, we don't have '{item}'.")
    else:
        qty = cf.get_quantity(f"How many {item}s? " )
        cf.add_to_cart(cart, item, qty=qty)
        item_count += qty
        

#if the cart is empty print a message; otherwise ask if they are a
#         student, call prepare_items (pass a COPY: list(cart.keys())),
#         then get_discount_rate, calculate_subtotal, calculate_totals,
#         and print_receipt.
if len(cart) == 0:
    print("Your cart is empty. Come back soon!")
    exit()

is_student = (input("Are you a student? (yes/no) ") in ("yes", "y"))

cf.prepare_items(list(cart.keys()), [])

totals = cf.calculate_totals(cf.calculate_subtotal(cart, menu), cf.get_discount_rate(item_count, is_student))
cf.print_receipt(cart, menu, totals)


#*args demo — print cf.quick_order("latte", "bagel", "latte")
print(cf.quick_order("latte", "bagel", "latte"))