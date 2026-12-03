"""
Campus Café — Phase 2: Interactive Ordering
Python Crash Course, Chapters 5–7 (builds on Phase 1)

Your name:
Date:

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
    "espresso": {"price": 3.00, "category": "drink"},
    "latte":    {"price": 4.75, "category": "drink"},
    # TODO 1: add "drip coffee" (2.50), "chai tea" (4.25),
    #         "bagel" (3.25, food), and "croissant" (3.75, food)
}

# TODO 2: Loop through menu.items() and print the menu grouped by
#         category: first all the drinks, then all the food.
#         Hint: an outer loop over ("drink", "food") and an if test.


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


# ---------------------------------------------------------------
# PART 3 — Chapter 5: if statements
# ---------------------------------------------------------------

# TODO 4: If the cart is empty, print "Your cart is empty. Come back soon!"
#         Otherwise do TODOs 5–9.

# TODO 5: Ask "Are you a student? (yes/no)". is_student should be True
#         if the answer is in ("yes", "y").

# TODO 6: Make a list called pending from the cart's keys and an empty
#         list called prepared. Use a while loop to pop() each item from
#         pending, print "Barista is preparing: ...", and append it to
#         prepared.

# TODO 7: Loop through cart.items() to print each receipt line and
#         compute subtotal and item_count.

# TODO 8: Use an if-elif-else chain to choose the discount:
#         student -> STUDENT_DISCOUNT, else 5+ items -> BULK_DISCOUNT,
#         else no discount. Print subtotal, discount (only if > 0),
#         tax (on the discounted amount), and total.

# TODO 9: Use the MODULO operator: if the whole-dollar part of the total
#         is even, print "Lucky even total — enjoy a free sticker!"

# CHALLENGE: Ask for a 1–5 rating and use a dictionary plus .get() to
#            print a different response for each rating.
