"""
Campus Café — Phase 3, Part B: Classes
Python Crash Course, Chapter 9

Your name:

Fill in each class. Replace 'pass' with working code.
Then finish cafe_app.py, which imports these classes.
"""

TAX_RATE = 0.0925
BULK_THRESHOLD = 5
BULK_DISCOUNT = 0.10
STUDENT_DISCOUNT = 0.15


class MenuItem:
    """A single item on the café menu."""

    def __init__(self, name, price, category="food"):
        # TODO: store name, price, and category as attributes
        pass

    def get_price(self):
        """Return the price of one of this item."""
        pass

    def label(self):
        """Return the name in title case, e.g. 'Bagel'."""
        pass

    def describe(self):
        """Return a menu line like 'Bagel                  $ 3.25'."""
        return f"{self.label():<22} ${self.get_price():>5.2f}"


class Drink(MenuItem):
    """A drink is a MenuItem that also has a size (INHERITANCE)."""

    SIZE_UPCHARGE = {"small": 0.00, "medium": 0.50, "large": 1.00}

    def __init__(self, name, price, size="small"):
        # TODO: call super().__init__() with category="drink",
        #       then store size
        pass

    def get_price(self):
        """OVERRIDE: base price + the upcharge for this size."""
        pass

    def label(self):
        """OVERRIDE: include the size, e.g. 'Large Latte'."""
        pass


class Customer:
    """A café customer who earns loyalty points."""

    def __init__(self, first, last, is_student=False):
        # TODO: store first, last, is_student, and loyalty_points = 0
        pass

    def full_name(self):
        """Return 'First Last' in title case."""
        pass

    def add_points(self, dollars_spent):
        """Add 1 point per WHOLE dollar. Ignore zero or negative amounts."""
        pass


class Order:
    """One customer's order: a list of (MenuItem, quantity) tuples."""

    def __init__(self, customer):
        # TODO: store the customer (an INSTANCE AS AN ATTRIBUTE)
        #       and an empty list called lines
        pass

    def add_item(self, item, qty=1):
        """Append (item, qty) to lines — but only if qty > 0."""
        pass

    def item_count(self):
        """Return the total number of items (add up the quantities)."""
        pass

    def subtotal(self):
        """Return the sum of price * qty for every line, rounded to 2."""
        pass

    def discount_rate(self):
        """Student -> 15%, else 5+ items -> 10%, else 0."""
        pass

    def discount(self):
        pass

    def tax(self):
        """Tax on (subtotal - discount), rounded to 2."""
        pass

    def total(self):
        pass

    def receipt(self):
        """RETURN (don't print) the receipt as one string.
        Build a list of lines, then return "\\n".join(lines)."""
        pass
