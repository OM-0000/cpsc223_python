"""
Campus Café — Phase 4: Testing your code
Python Crash Course, Chapter 11

Install pytest once:   python -m pip install --user pytest
Run from this folder:  pytest        (or  pytest -v)

Four example tests are written for you. Write the TODO tests yourself.
Every test function name must start with  test_
"""

import pytest

from cafe import MenuItem, Drink, Customer, Order
import storage


# ---------- Fixtures: reusable test data ----------

@pytest.fixture
def regular_customer():
    return Customer("ada", "lovelace")


@pytest.fixture
def student_customer():
    return Customer("grace", "hopper", is_student=True)


@pytest.fixture
def bagel():
    return MenuItem("bagel", 3.25)

@pytest.fixture
def latte():
    return Drink("latte", 4.75, "large")

@pytest.fixture
def new_order():
    return Order(Customer("john", "doe"))


# ---------- Examples ----------

def test_menu_item_price(bagel):
    assert bagel.get_price() == 3.25
    assert bagel.category == "food"


def test_drink_size_upcharge():
    assert Drink("latte", 4.75, size="small").get_price() == 4.75
    assert Drink("latte", 4.75, size="large").get_price() == 5.75


def test_full_name_is_title_case(regular_customer):
    assert regular_customer.full_name() == "Ada Lovelace"


def test_load_menu_missing_file_uses_default(tmp_path):
    # tmp_path is a fixture built into pytest: a fresh, empty folder
    menu = storage.load_menu(tmp_path / "nope.json")
    assert menu == storage.DEFAULT_MENU


# ---------- TODO: write these tests ----------

#test_loyalty_points: a new customer has 0 points; after
#      add_points(12.99) they have 12.
def test_loyalty_points(regular_customer):
    assert regular_customer.loyalty_points == 0
    regular_customer.add_points(12.99)
    assert regular_customer.loyalty_points == 12


#test_negative_points_ignored: add_points(-5) leaves points at 0.
def test_negative_points_ignored(regular_customer):
    regular_customer.add_points(-5)
    assert regular_customer.loyalty_points == 0

#test_empty_order: a new Order has item_count() 0 and total() 0.
def test_empty_order(new_order):
    assert new_order.item_count() == 0
    assert new_order.total() == 0

#test_order_subtotal: 2 bagels + 1 large latte -> 3 items, $12.25.
def test_order_subtotal(new_order, bagel, latte):
    new_order.add_item(bagel, qty=2)
    new_order.add_item(latte)
    assert new_order.item_count() == 3
    assert new_order.subtotal() == 12.25
    

#test_zero_quantity_not_added: add_item(bagel, 0) leaves lines empty.
def test_zero_quantity_not_added(new_order, bagel):
    new_order.add_item(bagel, 0)
    assert len(new_order.lines) == 0

#test_student_discount: student buys 4 bagels ($13.00):
#      discount is 1.95, total is 12.07 (use pytest.approx for the total).
def test_student_discount(new_order, bagel):
    new_order.customer.is_student = True
    new_order.add_item(bagel, 4)
    assert new_order.discount() == 1.95
    assert new_order.total() == pytest.approx(12.07)

#test_bulk_discount: regular customer buys 5 bagels: discount ~1.63
#      (use pytest.approx(1.63, abs=0.01)).
def test_bulk_discount(new_order, bagel):
    new_order.add_item(bagel, 5)
    assert new_order.discount() == pytest.approx(1.63, abs=0.01)

#test_load_menu_bad_json_uses_default: write "{ not json" to a
#      file in tmp_path and check load_menu returns DEFAULT_MENU.
def test_load_menu_bad_json_uses_default(tmp_path):
    (tmp_path / "test_menu.json").write_text("{ not json")
    menu = storage.load_menu(tmp_path / "test_menu.json")
    assert menu == storage.DEFAULT_MENU

#test_save_and_load_history: save the same order twice; save_order
#      returns 1 then 2; load_history has 2 entries.

def test_save_and_load_history(tmp_path, new_order):
    assert storage.save_order((tmp_path / "test_order_history.json"), new_order) == 1
    assert storage.save_order((tmp_path / "test_order_history.json"), new_order) == 2
    assert len(storage.load_history((tmp_path / "test_order_history.json"))) == 2

# CHALLENGE: Make one test FAIL on purpose. Read pytest's output.
#            What did it tell you? Fix it before you submit.
def test_load_menu_correct_json_doesnt_default(tmp_path):
    default_menu_as_input = """{
    "drinks": {"drip coffee": 2.50},
    "food": {"bagel": 3.25},
}"""

    given_menu_input = """{
    "drinks": {
        "espresso": 3.00,
        "latte": 4.75,
        "drip coffee": 2.50,
        "chai tea": 4.25,
        "cold brew": 4.00
    },
    "food": {
        "bagel": 3.25,
        "croissant": 3.75,
        "breakfast burrito": 6.50
    }
}"""
    (tmp_path / "test_menu.json").write_text(given_menu_input)
    menu = storage.load_menu(tmp_path / "test_menu.json")
    #assert menu == storage.DEFAULT_MENU
    # This fails and it tells me that tmp_path / "test_menu.json" was created and written to as expected with a properly formatted json menu.
    # I deduce this from not only the fact that asserting the menu in this case equals the default menu, but from checking the pytest output.
    # This output showed that the menu variable was populated with the text I wrote in for the menu, i.e. the proper json. It showed the assert
    #       failed when comparing this to the default menu, which doesn't include certain items and ends differently.
    # I did this earlier to make sure my syntax was correct.

    # To fix it, I will simply assert that proper json DOESN'T default UNLESS the input was the default
    # This statement says that if the menu dictionary equals the default menu dictionary in storage.py, then that means the given menu input was the same as would produce that dictionary when loaded.
    # And if the input wasn't the default menu, then the menu loaded would never be the default.
    # This ensures that the default menu is not just always chosen regardless of whether the json was proper or not.
    assert ((menu != storage.DEFAULT_MENU or given_menu_input == default_menu_as_input))