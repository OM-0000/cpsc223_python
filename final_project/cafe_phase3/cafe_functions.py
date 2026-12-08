"""
Campus Café — Phase 3, Part A: Refactor into functions
Python Crash Course, Chapter 8

Your name:

Move the logic from your Phase 2 program into these functions.
Replace each 'pass' with working code. Then finish order_app_functions.py.
"""

TAX_RATE = 0.0925
BULK_THRESHOLD = 5
BULK_DISCOUNT = 0.10
STUDENT_DISCOUNT = 0.15


def display_menu(menu, title="Campus Café"):
    """Print the menu grouped by category. 'title' has a DEFAULT value."""
    pass


def add_to_cart(cart, item, qty=1):
    """Add qty of item to the cart dictionary. Modifies cart IN PLACE
    (return nothing)."""
    pass


def get_quantity(prompt):
    """Keep asking with input(prompt) until the user types a whole number
    from 0 to 20. RETURN that number as an int."""
    pass


def calculate_subtotal(cart, menu):
    """RETURN the pre-discount subtotal for the cart."""
    pass


def get_discount_rate(item_count, is_student=False):
    """RETURN STUDENT_DISCOUNT for students, BULK_DISCOUNT for 5+ items,
    otherwise 0.0."""
    pass


def calculate_totals(subtotal, discount_rate, tax_rate=TAX_RATE):
    """RETURN a DICTIONARY with keys 'subtotal', 'discount', 'tax', 'total'
    (each rounded to 2 decimals). Tax applies after the discount."""
    pass


def print_receipt(cart, menu, totals):
    """Print a formatted receipt using the totals dictionary."""
    pass


def prepare_items(pending, prepared):
    """PASSING LISTS: pop each item from pending, print
    'Barista is preparing: ...', and append it to prepared."""
    pass


def quick_order(*items):
    """*ARGS: accept any number of item names and RETURN a cart dictionary
    with 1 of each (use add_to_cart!)."""
    pass


def build_customer(first, last, **info):
    """**KWARGS: RETURN a dictionary with first_name, last_name, and every
    extra keyword argument that was passed in."""
    pass
