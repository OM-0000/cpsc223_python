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

# TODO test_loyalty_points: a new customer has 0 points; after
#      add_points(12.99) they have 12.

# TODO test_negative_points_ignored: add_points(-5) leaves points at 0.

# TODO test_empty_order: a new Order has item_count() 0 and total() 0.

# TODO test_order_subtotal: 2 bagels + 1 large latte -> 3 items, $12.25.

# TODO test_zero_quantity_not_added: add_item(bagel, 0) leaves lines empty.

# TODO test_student_discount: student buys 4 bagels ($13.00):
#      discount is 1.95, total is 12.07 (use pytest.approx for the total).

# TODO test_bulk_discount: regular customer buys 5 bagels: discount ~1.63
#      (use pytest.approx(1.63, abs=0.01)).

# TODO test_load_menu_bad_json_uses_default: write "{ not json" to a
#      file in tmp_path and check load_menu returns DEFAULT_MENU.

# TODO test_save_and_load_history: save the same order twice; save_order
#      returns 1 then 2; load_history has 2 entries.

# CHALLENGE: Make one test FAIL on purpose. Read pytest's output.
#            What did it tell you? Fix it before you submit.
