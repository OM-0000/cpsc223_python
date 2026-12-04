"""
Campus Café — Phase 2: Interactive Ordering
Python Crash Course, Chapters 5–7 (builds on Phase 1)

Your name: Ossama Mostafa
Date: 3 Dec 2026

Our parallel lists from Phase 1 were fragile. Now the menu becomes a
dictionary, and the customer types their own order.
"""

TAX_RATE = 0.0925
CAFE_NAME = "Campus Café"
BULK_THRESHOLD = 5          # 5 or more items -> 10% off
BULK_DISCOUNT = 0.10
STUDENT_DISCOUNT = 0.15

# ---------------------------------------------------------------
# PART 1 — Chapter 6: Dictionaries
# ---------------------------------------------------------------
# A NESTED dictionary: each item maps to a dictionary of details.
menu = {
    "espresso":       {"price": 3.00, "category": "drink"},
    "latte":          {"price": 4.75, "category": "drink"},
    "drip coffee":    {"price": 2.50, "category": "drink"},
    "chai tea":       {"price": 4.25, "category": "drink"},
    "bagel":          {"price": 3.25, "category": "food"},
    "croissant":      {"price": 3.75, "category": "food"},
}

""" Target output:
===== CAMPUS CAFÉ MENU =====

Drinks:
  Espresso        $ 3.00
  Latte           $ 4.75
  Drip Coffee     $ 2.50
  Chai Tea        $ 4.25

Foods:
  Bagel           $ 3.25
  Croissant       $ 3.75
"""

menu_str = "===== CAMPUS CAFÉ MENU =====\n\n"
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


# ---------------------------------------------------------------
# PART 2 — Chapter 7: input() and while loops
# ---------------------------------------------------------------
cart = {}            # item name -> quantity
ordering = True      # a FLAG

# TODO 3: Write a while loop that runs while ordering is True:
#   a) ask "What would you like? (type 'done' to finish): "
#      and clean the answer with strip() and lower()
#   b) if they typed 'done', set the flag to False and continue
#   c) if the item is NOT IN the menu, print a sorry message and continue
#   d) ask how many; if the answer is not .isdigit(), print a message
#      and continue
#   e) convert it with int(). If it's 0, skip it. If it's over 20,
#      print "That's a catering order — please call ahead!" and continue.
#   f) add it to the cart:  cart[choice] = cart.get(choice, 0) + qty


while ordering:
    inp_str = input("What would you like? (type 'done' to finish): ")
    if inp_str == 'done':
        ordering = False
        continue
    inp_str = inp_str.lower().strip()
    if inp_str not in menu.keys():
        print(f"Sorry, we don't have '{inp_str}'.")
    else:
        quantity_int = input(f"How many {inp_str}s? ")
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
            cart[inp_str] = cart.get(inp_str, 0) + quantity_int

#print(cart)



# ---------------------------------------------------------------
# PART 3 — Chapter 5: if statements
# ---------------------------------------------------------------

if len(cart) == 0:
    print("Your cart is empty. Come back soon!")
    exit()

is_student = (input("Are you a student? (yes/no) ") in ("yes", "y"))


pending = [item for item in cart.keys()]
prepared = []
while len(pending) > 0:
    task_item = pending.pop()
    print(f"Barista is preparing: {task_item}")
    prepared.append(task_item)


""" Target output:

----- RECEIPT -----
2 x Latte         $  9.50
3 x Bagel         $  9.75
-------------------------
Subtotal          $ 19.25
Student discount  -$ 2.89
Tax               $  1.51
TOTAL             $ 17.88
"""


subtotal = 0
item_count = 0
discount = 0
tax = 0
total = 0
print("----- RECEIPT -----")
for item, qty in cart.items():
    item_count += qty
    line_price = qty * menu[item]["price"]
    subtotal += line_price

    price_lbl = f"$  {line_price:.2f}"
    padding = 20 - len(item.title())
    print(f"{qty} x {item.title()} {price_lbl:>{padding}}")

padding = 25

print("-------------------------")
price_lbl = f"$ {subtotal:.2f}"
print(f"Subtotal {price_lbl:>{padding - len("Subtotal")}}")


if is_student:
    discount = subtotal * STUDENT_DISCOUNT
    price_lbl = f"-$ {discount:.2f}"
    print(f"Student discount {price_lbl:>{padding - len("Student discount")}}")
elif item_count >= 5:
    discount = subtotal * BULK_DISCOUNT
    price_lbl = f"-$ {discount:.2f}"
    print(f"Bulk discount {price_lbl:>{padding - len("Bulk discount")}}")
else:
    discount = 0

tax = (subtotal-discount) * TAX_RATE
price_lbl = f"$ {tax:.2f}"
print(f"Tax  {price_lbl:>{padding - len("Tax")}}")

total = subtotal - discount + tax
price_lbl = f"$ {total:.2f}"
print(f"TOTAL {price_lbl:>{padding - len("TOTAL")}}")

# TODO 9: Use the MODULO operator: if the whole-dollar part of the total
#         is even, print "Lucky even total — enjoy a free sticker!"
if int(total) % 2 == 0:
    print("Lucky even total — enjoy a free sticker!")

# CHALLENGE: Ask for a 1–5 rating and use a dictionary plus .get() to
#            print a different response for each rating.
responses = {1 : "Sorry",
             2 : "Sorry, we'll improve.",
             3 : "Hey, not bad?",
             4 : "Glad you like it.",
             5 : "Thanks for the 5/5 rating!"}

rating = int(input("How would you rate this experience from 1-5? "))
print(responses.get(rating))
