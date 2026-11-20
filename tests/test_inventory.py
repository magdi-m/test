import pytest

from src.inventory import (
    Inventory,
    Item,
    OutOfStockError,
    UnknownItemError,
)


@pytest.fixture
def inventory():
    inv = Inventory()
    inv.add(Item("apple", 10.0), quantity=10)
    return inv


@pytest.fixture
def stocked_inventory():
    inv = Inventory()
    inv.add(Item("apple", 10.0), quantity=10)
    inv.add(Item("banana", 5.0), quantity=5)
    inv.add(Item("cherry", 2.0), quantity=2)
    return inv


# --- Item ---


def test_item_default_quantity_is_zero():
    item = Item("pear", 3.0)
    assert item.quantity == 0


def test_item_empty_name_raises_value_error():
    with pytest.raises(ValueError):
        Item("", 1.0)


def test_item_negative_price_raises_value_error():
    with pytest.raises(ValueError):
        Item("pear", -1.0)


def test_item_negative_quantity_raises_value_error():
    with pytest.raises(ValueError):
        Item("pear", 1.0, quantity=-1)


# --- Inventory.add ---


def test_add_new_item_stores_given_quantity():
    inv = Inventory()
    inv.add(Item("pear", 3.0), quantity=4)
    item = inv.find("pear")
    assert item.quantity == 4
    assert item.price == pytest.approx(3.0)


def test_add_existing_item_increases_quantity(inventory):
    inventory.add(Item("apple", 10.0), quantity=5)
    assert inventory.find("apple").quantity == 15


@pytest.mark.parametrize("quantity", [0, -1])
def test_add_non_positive_quantity_raises_value_error(inventory, quantity):
    with pytest.raises(ValueError):
        inventory.add(Item("pear", 3.0), quantity=quantity)


# --- Inventory.remove ---


def test_remove_partial_quantity_decreases_quantity(inventory):
    inventory.remove("apple", quantity=4)
    assert inventory.find("apple").quantity == 6


def test_remove_whole_quantity_deletes_item(inventory):
    inventory.remove("apple", quantity=10)
    with pytest.raises(UnknownItemError):
        inventory.find("apple")


def test_remove_unknown_item_raises(inventory):
    with pytest.raises(UnknownItemError):
        inventory.remove("banana")


def test_remove_more_than_available_raises_out_of_stock_error(inventory):
    with pytest.raises(OutOfStockError):
        inventory.remove("apple", quantity=11)
    assert inventory.find("apple").quantity == 10


@pytest.mark.parametrize("quantity", [0, -1])
def test_remove_non_positive_quantity_raises_value_error(inventory, quantity):
    with pytest.raises(ValueError):
        inventory.remove("apple", quantity=quantity)


# --- Inventory.find ---


def test_find_existing_item_returns_item(inventory):
    assert inventory.find("apple").name == "apple"


def test_find_unknown_item_raises_unknown_item_error(inventory):
    with pytest.raises(UnknownItemError):
        inventory.find("banana")


# --- Inventory.total_value ---


def test_total_value_empty_inventory_is_zero():
    assert Inventory().total_value() == 0.0


def test_total_value_multiple_items(stocked_inventory):
    assert stocked_inventory.total_value() == pytest.approx(129.0)


def test_total_value_rounds_result_to_two_decimals():
    inv = Inventory()
    inv.add(Item("a", 0.1), quantity=1)
    inv.add(Item("b", 0.1), quantity=1)
    inv.add(Item("c", 0.1), quantity=1)
    assert inv.total_value() == 0.3


# --- Inventory.low_stock ---


def test_low_stock_default_threshold_returns_items_at_or_below_five(
    stocked_inventory,
):
    assert stocked_inventory.low_stock() == ["banana", "cherry"]


def test_low_stock_explicit_threshold_returns_matching_items(stocked_inventory):
    assert stocked_inventory.low_stock(threshold=2) == ["cherry"]


def test_low_stock_returns_names_sorted_alphabetically():
    inv = Inventory()
    inv.add(Item("pear", 1.0), quantity=5)
    inv.add(Item("apple", 1.0), quantity=2)
    assert inv.low_stock() == ["apple", "pear"]


def test_low_stock_negative_threshold_raises_value_error(inventory):
    with pytest.raises(ValueError):
        inventory.low_stock(-1)


# --- Inventory.apply_discount ---


@pytest.mark.parametrize(
    "percent, expected",
    [
        (0, 100.0),
        (10, 90.0),
        (100, 0.0),
    ],
)
def test_apply_discount_valid_percent(inventory, percent, expected):
    assert inventory.apply_discount(percent) == pytest.approx(expected)


def test_apply_discount_negative_percent_raises_value_error(inventory):
    with pytest.raises(ValueError):
        inventory.apply_discount(-1)


def test_apply_discount_above_hundred_raises_value_error(inventory):
    with pytest.raises(ValueError):
        inventory.apply_discount(101)
