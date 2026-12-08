"""
Campus Café — Phase 3, Part A: Refactor into functions
Python Crash Course, Chapter 8

Your name: Ossama Mostafa

Move the logic from your Phase 2 program into these functions.
Replace each 'pass' with working code. Then finish order_app_functions.py.
"""

TAX_RATE = 0.0925
BULK_THRESHOLD = 5
BULK_DISCOUNT = 0.10
STUDENT_DISCOUNT = 0.15


def display_menu(menu, title="Campus Café"):
    """Print the menu grouped by category. 'title' has a DEFAULT value."""
    menu_str = f"===== {title} MENU =====\n\n"
    drinks_str = "Drinks:\n"
    foods_str = "Foods:\n"
    for name, info in menu.items():
        if info["category"] == "drink":
            price_str = f"$ {info["price"]:.2f}"
            num = 22 - len(name.title())
            drinks_str += (f"  {name.title()} {price_str:>{num}}\n")
        if info["category"] == "food":
            price_str = f"$ {info["price"]:.2f}"
            num = 22 - len(name.title())
            foods_str += (f"  {name.title()} {price_str:>{num}}\n")

    menu_str += drinks_str
    menu_str += foods_str
    print(menu_str)


def add_to_cart(cart, item, qty=1):
    """Add qty of item to the cart dictionary. Modifies cart IN PLACE
    (return nothing)."""
    cart[item] = cart.get(item, 0) + qty


def get_quantity(prompt):
    """Keep asking with input(prompt) until the user types a whole number
    from 0 to 20. RETURN that number as an int."""
    while True:
        quantity_int = input(prompt)
        if not quantity_int.isdigit():
            print(f"Please enter a whole number.")
            continue
        else:
            quantity_int = int(quantity_int)
        
        if quantity_int == 0:
            continue
        elif quantity_int > 20:
            print("That's a catering order — please call ahead!")
            continue
        else:
            return quantity_int


def calculate_subtotal(cart, menu):
    """RETURN the pre-discount subtotal for the cart."""
    subtotal = 0
    for item, qty in cart.items():
        subtotal = qty * menu[item]["price"]
    return subtotal


def get_discount_rate(item_count, is_student=False):
    """RETURN STUDENT_DISCOUNT for students, BULK_DISCOUNT for 5+ items,
    otherwise 0.0."""
    if is_student:
        return STUDENT_DISCOUNT
    elif item_count >= BULK_THRESHOLD:
        return BULK_DISCOUNT
    else:
        return 0.0


def calculate_totals(subtotal, discount_rate, tax_rate=TAX_RATE):
    """RETURN a DICTIONARY with keys 'subtotal', 'discount', 'tax', 'total'
    (each rounded to 2 decimals). Tax applies after the discount."""

    discount_int = subtotal * discount_rate
    tax_int = (subtotal - discount_int) * tax_rate
    total_int = subtotal - discount_int + tax_int
    totals_dict = {'subtotal': subtotal,
                   'discount': discount_int,
                   'tax': tax_int,
                   'total': total_int,}
    return totals_dict
    


def print_receipt(cart, menu, totals):
    """Print a formatted receipt using the totals dictionary."""
#Print title/header
    print("----- RECEIPT -----")
#Print receipt items and their prices
    for item, qty in cart.items():
        line_price = qty * menu[item]["price"]
        price_lbl = f"$  {line_price:.2f}"
        padding = 20 - len(item.title())
        print(f"{qty} x {item.title()} {price_lbl:>{padding}}")    

#Line break after receipt items
    print("-------------------------")
#Print subtotal
    padding = 25
    price_lbl = f"$ {totals['subtotal']:.2f}"
    print(f"Subtotal {price_lbl:>{padding - len("Subtotal")}}")

#Print discount
    price_lbl = f"-$ {totals['discount']:.2f}"
    print(f"Discount {price_lbl:>{padding - len("Discount")}}")
#Print tax
    price_lbl = f"$ {totals['tax']:.2f}"
    print(f"Tax {price_lbl:>{padding - len("Tax")}}")
#Print total
    price_lbl = f"$ {totals['total']:.2f}"
    print(f"TOTAL {price_lbl:>{padding - len("TOTAL")}}")


def prepare_items(pending, prepared):
    """PASSING LISTS: pop each item from pending, print
    'Barista is preparing: ...', and append it to prepared."""
    while len(pending) > 0:
        task_item = pending.pop()
        print(f"Barista is preparing: {task_item}")
        prepared.append(task_item)


def quick_order(*items):
    """*ARGS: accept any number of item names and RETURN a cart dictionary
    with 1 of each (use add_to_cart!)."""
    cart = {}
    for item in items:
        add_to_cart(cart, item, 1)
    return cart


def build_customer(first, last, **info):
    """**KWARGS: RETURN a dictionary with first_name, last_name, and every
    extra keyword argument that was passed in."""
    customer={'first_name': first,
              'last_name': last,
              }
    for k, v in info.items():
        customer[k] = v

    return customer
