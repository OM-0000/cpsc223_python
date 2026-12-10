"""
Campus Café — Phase 3, Part B: Main program using classes.
"""

from random import choice                          # standard library

from pathlib import Path
import storage

HERE = Path(__file__).parent
MENU_FILE = HERE / "menu.json"
HISTORY_FILE = HERE / "order_history.json"
LOYALTY_FILE = HERE / "loyalty.json"

#import MenuItem, Drink, Customer, and Order from cafe
from cafe import MenuItem
from cafe import Drink
from cafe import Customer
from cafe import Order

menu = storage.load_menu(MENU_FILE)
menu_list = []





for item, price in menu["drinks"].items():
    nItem = Drink(item, price)
    menu_list.append(nItem)

for item, price in menu["food"].items():
    nItem = MenuItem(item, price)
    menu_list.append(nItem)


def show_menu(menu_list):
    """Print DRINKS and FOODS, then use choice() to announce a random
    food special."""

    menu_str = f"===== CAMPUS CAFÉ MENU =====\n"
    drinks_str = "Drinks (small / +$0.50 medium / +$1.00 large):\n"
    foods_str = "Food:\n"

    for item in menu_list:
        if item.category == "drink":
            price_str = f"$ {item.get_price():.2f}"
            num = 22 - len(item.label())
            drinks_str += (f"  {item.label()} {price_str:>{num}}\n")
        if item.category == "food":
            price_str = f"$ {item.get_price():.2f}"
            num = 22 - len(item.label())
            foods_str += (f"  {item.label()} {price_str:>{num}}\n")

    menu_str += drinks_str
    menu_str += foods_str
    print(menu_str)
    print("")

    print(f"Today's random special pick: {choice(menu_list).label()}")
    print("")


def ask_size():
    """Keep asking until the answer is a key in Drink.SIZE_UPCHARGE."""
    size = input("Size (small/medium/large): ")
    while size not in Drink.SIZE_UPCHARGE:
        print("Please choose small, medium, or large.")
        size = input("Size (small/medium/large): ")
    return size


def ask_quantity():
    """Keep asking until they type a whole number 0–20; return it."""

    while True:
        try:
            quantity_int = input("How many? ")
            print("")
            quantity_int = int(quantity_int)
        except ValueError:
            print("Please enter a whole number.")
        else:
            if quantity_int > 0 and quantity_int <= 20:
                return quantity_int
            elif quantity_int > 20:
                print("That's a catering order — please call ahead!")



def main():
    #show the menu; ask first name, last name, and student status;
    #         create a Customer and an Order.
    show_menu(menu_list)

    loyalty = storage.load_loyalty(LOYALTY_FILE)
    fname = input("First name: ")
    lname = input("Last name: ")
    resp_str = input("Are you a student? (yes/no): ")
    print("")
    if resp_str in ["yes", "y"]:
        is_student = True
    else:
        is_student = False

    customer = Customer(fname, lname, is_student)
    customer.loyalty_points = loyalty.get(customer.full_name(), 0)
    if customer.loyalty_points > 0:
        print("Welcome back!")


    #ordering loop. If the name is in DRINKS make a Drink (ask the
    #         size); elif in FOODS make a MenuItem; else print sorry and
    #         continue. Then order.add_item(item, ask_quantity()).
    cart = Order(customer)
    while True:
        order_item = input("What would you like? (type 'done' to finish): ")
        if order_item == 'done':
                break
        order_item = order_item.lower().strip()

        if order_item in menu["drinks"].keys():
            size = ask_size()
            nDrink = Drink(order_item, menu["drinks"][order_item], size)
            qty = ask_quantity()
            cart.add_item(nDrink, qty)
        elif order_item in menu["food"].keys():
            nFood = MenuItem(order_item, menu["food"][order_item])
            qty = ask_quantity()
            cart.add_item(nFood, qty)
        else:
            print(f"Sorry we don't have '{order_item}'.")
            

    #if the order is empty, print a message and return.
    #         Otherwise print order.receipt(), add loyalty points for the
    #         total, and print the customer's new point balance.
    if cart.item_count() == 0:
        print("Your cart is empty. Come back soon!")
        exit()

    print(cart.receipt())
    print(f"{customer.full_name()} now has {customer.loyalty_points} loyalty points.")
    loyalty[customer.full_name()] = customer.loyalty_points
    storage.save_loyalty(LOYALTY_FILE, loyalty)

    count = storage.save_order(HISTORY_FILE, cart)
    print(f"Order saved. That's order #{count} in the history file.")


main()
