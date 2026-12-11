"""
Campus Café — Phase 4: Saving and loading data
Python Crash Course, Chapter 10

Your name: Ossama Mostafa

Copy cafe.py and cafe_app.py from your Phase 3 folder into this folder,
then complete these functions. Replace each 'pass' with working code.
"""

import json
from pathlib import Path

DEFAULT_MENU = {
    "drinks": {"drip coffee": 2.50},
    "food": {"bagel": 3.25},
}


def load_menu(path):
    """Read the menu from a JSON file and RETURN it as a dictionary.

    Use try / except / else:
      - FileNotFoundError  -> print a warning, return DEFAULT_MENU
      - json.JSONDecodeError -> print a warning, return DEFAULT_MENU
      - else -> return the menu you loaded
    """
    menu_dict = DEFAULT_MENU

    path = Path(path)
    try:
        with open(path) as file_object:
            menu_dict = json.loads(file_object.read())
    except FileNotFoundError:
        print("Warning: menu.json not found. Using the default menu.")
        return DEFAULT_MENU
    except json.JSONDecodeError:
        print("Warning: menu.json not found. Using the default menu.")
        return DEFAULT_MENU
    else:
        return menu_dict


def load_loyalty(path):
    """RETURN a dictionary of 'First Last' -> points.
    If the file doesn't exist yet (use path.exists()), return {}.
    If the JSON is broken, return {}."""
    path = Path(path)
    if not path.exists():
        return {}

    loyalty_dict = {}
    try:
        with open(path) as file_object:
            loyalty_dict = json.loads(file_object.read())
    except json.JSONDecodeError:
        return {}
    else:
        return loyalty_dict


def save_loyalty(path, loyalty):
    """Write the loyalty dictionary to path with json.dumps(..., indent=4)
    and Path.write_text()."""
    path = Path(path)
    path.write_text(json.dumps(loyalty, indent=4))



def order_to_dict(order):
    """json can't store Order objects. RETURN a plain dictionary:
    {"customer": "Ada Lovelace",
     "items": [{"name": "latte", "qty": 2, "each": 5.75}, ...],
     "total": 19.67}
    """
    order_dict = {"customer" : order.customer.full_name(),
                  "items" : [],
                  "total" : 0}

    for item, qty in order.lines:
        temp_dict = {"name": item.label(), "qty": qty, "each": item.get_price()}
        order_dict["items"].append(temp_dict)
        order_dict["total"] += qty * item.get_price()

    return order_dict


def save_order(path, order):
    """APPEND one order to the history file (a JSON list).
    1. Try to load the existing list. If the file is missing or broken,
       fail SILENTLY (use 'pass') and start with an empty list.
    2. Append order_to_dict(order).
    3. Write the whole list back to the file.
    4. RETURN how many orders are now in the history."""
    order_list = []
    path = Path(path)
    try:
        with open(path) as file_object:
            text = file_object.read()
            order_list = json.loads(text)
    except FileNotFoundError:
        pass
    except json.JSONDecodeError:
        pass
    else:
        pass

    order_list.append(order_to_dict(order))
    path.write_text(json.dumps(order_list))    
    
    return len(order_list)


def load_history(path):
    """RETURN the list of past orders, or [] if there is no valid file."""
    path = Path(path)
    order_list = []
    try:
        with open(path) as file_object:
            text = file_object.read()
            order_list = json.loads(text)
    except FileNotFoundError:
        pass
    except json.JSONDecodeError:
        pass
    else:        
        pass
    
    return order_list
