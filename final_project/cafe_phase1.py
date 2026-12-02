"""
Campus Café — Phase 1: Menu Board & Receipt Basics
Python Crash Course, Chapters 1–4

Your name: Ossama Mostafa
Date: 1 Dec 2026

Complete each TODO in order. Run the file after every step!
"""

# ---------------------------------------------------------------
# PART 1 — Chapter 2: Variables, strings, numbers
# ---------------------------------------------------------------
CAFE_NAME = "  campus café  "     # messy on purpose
TAX_RATE = 0.0925

cafe_name = (CAFE_NAME.strip()).title()
print(f"Welcome to {cafe_name}!")
print(f"Today's tax rate is {TAX_RATE*100}%.")

MAX_DAILY_ORDERS = 1000
print(f"We can serve up to {MAX_DAILY_ORDERS} orders a day.")

open_hour, close_hour = 7, 19
print(f"Open {open_hour}:00 to {close_hour}:00 ({close_hour-open_hour} hours)")

raw_code = "item-latte"
print(f"Register code '{raw_code}' -> '{raw_code.removeprefix('item-')}'")


# ---------------------------------------------------------------
# PART 2 — Chapter 3: Lists
# ---------------------------------------------------------------
menu_items = ["latte", "drip coffee", "bagel", "muffin", "chai tea"]
menu_prices = [4.75, 2.50, 3.25, 3.00, 4.25]   # same order as menu_items

print(f"First item: {menu_items[0].title()}")
print(f"Last item: {menu_items[-1].title()}")

menu_items.append("iced tea")
menu_prices.append(3.50)

menu_items.insert(0, "espresso")
menu_prices.insert(0, 3.00)

idx = menu_items.index("muffin")
menu_items.remove("muffin")
del menu_prices[idx]

print(f"Discontinued: {menu_items.pop().title()} (${menu_prices.pop():.2f})")

for num, item in enumerate(sorted(menu_items), start=1):
    print(f"{num}. {item.title()}")
for num, item in enumerate(menu_items, start=1):
    print(f"{num}. {item.title()}")
print(f"Length is {len(menu_items)}")


# ---------------------------------------------------------------
# PART 3 — Chapter 4: Working with lists
# ---------------------------------------------------------------
print("===== CAMPUS CAFÉ MENU =====")
for idx in range(len(menu_items)):
    print(f"{idx+1}. {menu_items[idx].title():<15} ${menu_prices[idx]:>5.2f}")

# TODO 13: Print the cheapest, priciest, and average price using
#          min(), max(), sum(), and len().
print("")
avg = f"${(sum(menu_prices)/len(menu_prices)):.2f}"
print(f"Cheapest item price: ${min(menu_prices):>.2f}")
print(f"Priciest item price: ${max(menu_prices):>.2f}")
print(f"Average price: {avg:>11}")
print("")

prices_with_tax = [round(n + n * TAX_RATE, 2) for n in menu_prices]
print(f"Prices with tax: {prices_with_tax}")

print(f"Today's top picks: {menu_items[:3]}")
print("")

weekend_menu = menu_items[:]
weekend_menu.append("pancakes")
print(f"Weekend menu: {weekend_menu}")
print(f"Normal menu: {menu_items}")

SIZES = ("small", "medium", "large")
STORE_HOURS = ("7:00 AM", "7:00 PM")
print(f"Sizes tuple: {SIZES}")
print(f"Store hours tuple: {STORE_HOURS}")
#SIZES[0] = "test" causes TypeError: 'tuple' object does not support item assignment

# ---------------------------------------------------------------
# PART 4 — Put it together: a receipt
# ---------------------------------------------------------------
order = ["latte", "bagel", "latte"]

# TODO 18: Loop through order. For each item, look up its price
#          (hint: menu_prices[menu_items.index(item)]), print the line,
#          and add it to a running subtotal. Then print the subtotal,
#          tax, and total, each formatted to 2 decimal places.

subtotal = 0
tax = 0

print("----- RECEIPT -----")
for item in order:
    price_float = menu_prices[menu_items.index(item)]
    subtotal += price_float
    print(f"{item.title():<15} ${price_float:.2f}")

tax = subtotal * TAX_RATE

print("-----------------------")
print(f"Subtotal\t$ {subtotal:.2f}")
print(f"Tax     \t$ {tax:.2f}")
print(f"TOTAL   \t$ {(subtotal+tax):.2f}")