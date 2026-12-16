from decimal import Decimal

import pytest


def assert_added(inventory, price, quantity):
    product = inventory.find_product("A1")
    assert product is not None
    assert product.name == "Mouse"
    assert isinstance(product.price, Decimal)
    assert product.price == price
    assert isinstance(product.quantity, int)
    assert product.quantity == quantity
    assert inventory.filename.read_text(encoding="utf-8").splitlines() == [
        f"A1,Mouse,{price},{quantity}"
    ]


@pytest.mark.parametrize(
    "price, quantity", [("24.99", "5"), ("0", "0"), ("0.01", "1000000")]
)
def test_add_product_accepts_valid_numbers(
    empty_inventory, simulate_input, price, quantity
):
    simulate_input("a1", "Mouse", price, quantity)
    empty_inventory.add_product()

    assert_added(empty_inventory, Decimal(price), int(quantity))


@pytest.mark.parametrize(
    "bad_price",
    ["-1", "-0.01", "abc", "12.3.4", "", "   ", "NaN", "sNaN", "Infinity", "-Infinity"],
)
def test_add_product_retries_invalid_price(
    empty_inventory, simulate_input, capsys, bad_price
):
    simulate_input("A1", "Mouse", bad_price, "24.99", "5")
    empty_inventory.add_product()

    assert "error" in capsys.readouterr().out.lower()
    assert_added(empty_inventory, Decimal("24.99"), 5)


@pytest.mark.parametrize(
    "bad_quantity", ["-1", "1.5", "3.0", "abc", "NaN", "Infinity", "", "   "]
)
def test_add_product_retries_invalid_quantity(
    empty_inventory, simulate_input, capsys, bad_quantity
):
    simulate_input("A1", "Mouse", "24.99", bad_quantity, "5")
    empty_inventory.add_product()

    assert "error" in capsys.readouterr().out.lower()
    assert_added(empty_inventory, Decimal("24.99"), 5)


@pytest.mark.parametrize("sku", ["", "   ", "A,1"])
def test_add_product_rejects_invalid_sku(
    populated_inventory, simulate_input, assert_rejected, sku
):
    simulate_input(sku)
    populated_inventory.add_product()

    assert_rejected()


@pytest.mark.parametrize("bad_name", ["", "   ", "Mouse, Wireless"])
def test_add_product_retries_invalid_name(
    empty_inventory, simulate_input, capsys, bad_name
):
    simulate_input("A1", bad_name, "Mouse", "24.99", "5")
    empty_inventory.add_product()

    assert "error" in capsys.readouterr().out.lower()
    assert_added(empty_inventory, Decimal("24.99"), 5)
