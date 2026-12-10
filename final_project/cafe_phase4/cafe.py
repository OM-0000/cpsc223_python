"""
Campus Café — Phase 3, Part B: Classes
Python Crash Course, Chapter 9

Your name: Ossama Mostafa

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
        #store name, price, and category as attributes
        self.name = name
        self.price = price
        self.category = category

    def get_price(self):
        """Return the price of one of this item."""
        return self.price

    def label(self):
        """Return the name in title case, e.g. 'Bagel'."""
        return self.name.title()

    def describe(self):
        """Return a menu line like 'Bagel                  $ 3.25'."""
        return f"{self.label():<22} ${self.get_price():>5.2f}"


class Drink(MenuItem):
    """A drink is a MenuItem that also has a size (INHERITANCE)."""

    SIZE_UPCHARGE = {"small": 0.00, "medium": 0.50, "large": 1.00}

    def __init__(self, name, price, size="small"):
        #call super().__init__() with category="drink",
        #       then store size
        super().__init__(name, price, "drink")
        self.size = size

    def get_price(self):
        """OVERRIDE: base price + the upcharge for this size."""
        return self.price + self.SIZE_UPCHARGE[self.size]

    def label(self):
        """OVERRIDE: include the size, e.g. 'Large Latte'."""
        return (f"{self.size.title()} {self.name.title()}")


class Customer:
    """A café customer who earns loyalty points."""

    def __init__(self, first, last, is_student=False):
        #store first, last, is_student, and loyalty_points = 0
        self.first = first
        self.last = last
        self.is_student = is_student
        self.loyalty_points = 0

    def full_name(self):
        """Return 'First Last' in title case."""
        return f"{self.first.title()} {self.last.title()}"

    def add_points(self, dollars_spent):
        """Add 1 point per WHOLE dollar. Ignore zero or negative amounts."""
        points = int(dollars_spent)
        if points > 0:
            self.loyalty_points += points


class Order:
    """One customer's order: a list of (MenuItem, quantity) tuples."""

    def __init__(self, customer):
        #store the customer (an INSTANCE AS AN ATTRIBUTE)
        #       and an empty list called lines
        self.customer = customer
        self.lines = []

    def add_item(self, item, qty=1):
        """Append (item, qty) to lines — but only if qty > 0."""
        if qty > 0:
            self.lines.append((item, qty))

    def item_count(self):
        """Return the total number of items (add up the quantities)."""
        num_items = 0
        for i, q in self.lines:
            num_items += q
        return num_items

    def subtotal(self):
        """Return the sum of price * qty for every line, rounded to 2."""
        subtotal = 0.00
        for i, q in self.lines:
            subtotal += i.get_price() * q
        return round(subtotal, 2)

    def discount_rate(self):
        """Student -> 15%, else 5+ items -> 10%, else 0."""
        if self.customer.is_student:
            return STUDENT_DISCOUNT
        elif self.item_count() >= BULK_THRESHOLD:
            return BULK_DISCOUNT
        else:
            return 0

    def discount(self):
        return (self.subtotal() * self.discount_rate())

    def tax(self):
        """Tax on (subtotal - discount), rounded to 2."""
        return round((self.subtotal() - self.discount())*TAX_RATE,2)

    def total(self):
        return self.subtotal() - self.discount() + self.tax()

    def receipt(self):
        """RETURN (don't print) the receipt as one string.
        Build a list of lines, then return "\\n".join(lines)."""

        receipt_lines = []

        #Print title/header
        receipt_lines.append("----- RECEIPT -----")
    #Print receipt items and their prices
        for item, qty in self.lines:
            line_price = qty * item.get_price()
            price_lbl = f"$  {line_price:.2f}"
            padding = 20 - len(item.label())
            receipt_lines.append(f"{qty} x {item.label()} {price_lbl:>{padding}}")    

    #Line break after receipt items
        receipt_lines.append("-------------------------")
    #Print subtotal
        padding = 25
        price_lbl = f"$ {self.subtotal():.2f}"
        receipt_lines.append(f"Subtotal {price_lbl:>{padding - len("Subtotal")}}")

    #Print discount
        price_lbl = f"-$ {self.discount():.2f}"
        receipt_lines.append(f"Discount {price_lbl:>{padding - len("Discount")}}")
    #Print tax
        price_lbl = f"$ {self.tax():.2f}"
        receipt_lines.append(f"Tax {price_lbl:>{padding - len("Tax")}}")
    #Print total
        price_lbl = f"$ {self.total():.2f}"
        receipt_lines.append(f"TOTAL {price_lbl:>{padding - len("TOTAL")}}")

        self.customer.add_points(self.total())

        return "\n".join(receipt_lines)
