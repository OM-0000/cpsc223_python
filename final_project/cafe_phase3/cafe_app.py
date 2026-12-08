"""
Campus Café — Phase 3, Part B: Main program using classes.
"""

from random import choice                          # standard library

# TODO 1: import MenuItem, Drink, Customer, and Order from cafe

DRINKS = {"espresso": 3.00, "latte": 4.75, "drip coffee": 2.50, "chai tea": 4.25}
FOODS = {"bagel": 3.25, "croissant": 3.75}


def show_menu():
    """Print DRINKS and FOODS, then use choice() to announce a random
    food special."""
    pass  # TODO 2


def ask_size():
    """Keep asking until the answer is a key in Drink.SIZE_UPCHARGE."""
    pass  # TODO 3


def ask_quantity():
    """Keep asking until they type a whole number 0–20; return it."""
    pass  # TODO 4


def main():
    # TODO 5: show the menu; ask first name, last name, and student status;
    #         create a Customer and an Order.

    # TODO 6: ordering loop. If the name is in DRINKS make a Drink (ask the
    #         size); elif in FOODS make a MenuItem; else print sorry and
    #         continue. Then order.add_item(item, ask_quantity()).

    # TODO 7: if the order is empty, print a message and return.
    #         Otherwise print order.receipt(), add loyalty points for the
    #         total, and print the customer's new point balance.
    pass


main()
