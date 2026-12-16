from decimal import Decimal

import pytest

from inventory import InventoryManagement, Product


def displayed_skus(capsys):
    return [line.split(",", 1)[0] for line in capsys.readouterr().out.splitlines()]


def test_product_normalizes_sku_and_serializes():
    product = Product("abc-101", "Mouse", Decimal("24.99"), 5)

    assert product.sku == "ABC-101"
    assert str(product) == "ABC-101,Mouse,24.99,5"


def test_find_product_is_case_insensitive(populated_inventory):
    assert populated_inventory.find_product("p1").name == "Zebra Mouse"
    assert populated_inventory.find_product("missing") is None


@pytest.mark.parametrize("sku", ["P1", "p1"])
def test_add_duplicate_sku_is_rejected(
    populated_inventory, simulate_input, assert_rejected, sku
):
    simulate_input(sku)
    populated_inventory.add_product()

    assert_rejected()


def test_update_product_persists_changes(populated_inventory, simulate_input):
    simulate_input("p1", "Desk Lamp", "9.99", "3")
    populated_inventory.update_product()

    for inventory in (populated_inventory, InventoryManagement(populated_inventory.filename)):
        product = inventory.find_product("P1")
        assert product.name == "Desk Lamp"
        assert product.price == Decimal("9.99")
        assert product.quantity == 3


@pytest.mark.parametrize(
    "name, price, quantity, expected",
    [
        ("Lamp", "-1", "2", ("Lamp", Decimal("12.50"), 2)),
        ("Lamp", "8.99", "1.5", ("Lamp", Decimal("8.99"), 6)),
        ("   ", "8.99", "2", ("Zebra Mouse", Decimal("8.99"), 2)),
    ],
)
def test_update_preserves_invalid_fields(
    populated_inventory, simulate_input, capsys, name, price, quantity, expected
):
    simulate_input("P1", name, price, quantity)
    populated_inventory.update_product()

    assert "error" in capsys.readouterr().out.lower()
    for inventory in (populated_inventory, InventoryManagement(populated_inventory.filename)):
        product = inventory.find_product("P1")
        assert (product.name, product.price, product.quantity) == expected


@pytest.mark.parametrize("last_product", [False, True])
def test_remove_product_persists_deletion(tmp_path, simulate_input, last_product):
    path = tmp_path / "products.txt"
    remaining = "" if last_product else "B,Pen,1.00,4\n"
    path.write_text("A,Book,3.00,1\n" + remaining, encoding="utf-8")
    inventory = InventoryManagement(path)

    simulate_input("a")
    inventory.remove_product()

    assert inventory.find_product("A") is None
    assert path.read_text(encoding="utf-8") == remaining
    assert InventoryManagement(path).find_product("A") is None


@pytest.mark.parametrize("operation", ["update_product", "remove_product"])
def test_unknown_sku_does_not_change_inventory(
    populated_inventory, simulate_input, assert_rejected, operation
):
    simulate_input("missing")
    getattr(populated_inventory, operation)()

    assert_rejected()


def test_sorted_listing_preserves_original_order(populated_inventory, capsys):
    original = ["P1", "P2", "P3", "P4"]
    populated_inventory.get_all_products()
    assert displayed_skus(capsys) == original

    populated_inventory.get_all_products(name_sorted=True)
    assert displayed_skus(capsys) == ["P2", "P3", "P4", "P1"]

    populated_inventory.get_all_products()
    assert displayed_skus(capsys) == original


def test_empty_inventory_listing(empty_inventory, capsys):
    empty_inventory.get_all_products()
    assert "empty" in capsys.readouterr().out.lower()


def test_keyword_search_is_case_insensitive(populated_inventory, simulate_input, capsys):
    simulate_input("mOuSe")
    populated_inventory.get_products_keyword()

    assert displayed_skus(capsys) == ["P1", "P3"]


@pytest.mark.parametrize("threshold, expected", [("5", ["P2", "P3", "P4"]), ("0", ["P2"])])
def test_low_stock_report_includes_threshold(
    populated_inventory, simulate_input, capsys, threshold, expected
):
    simulate_input(threshold)
    populated_inventory.get_inventory_report()

    assert displayed_skus(capsys) == expected


def assert_query_result(inventory, capsys, original, expected=None):
    output = capsys.readouterr().out.splitlines()
    records = original.decode("utf-8").splitlines()
    if expected is None:
        assert any("error" in line.lower() for line in output)
        assert not set(records).intersection(output)
    else:
        assert output == [expected]

    inventory.get_all_products()
    assert capsys.readouterr().out.splitlines() == records
    assert inventory.filename.read_bytes() == original


@pytest.mark.parametrize("sku", ["P1", "p1"])
def test_get_product_displays_matching_product(
    populated_inventory, simulate_input, capsys, sku
):
    original = populated_inventory.filename.read_bytes()
    simulate_input(sku)
    populated_inventory.get_product()

    assert_query_result(populated_inventory, capsys, original, "P1,Zebra Mouse,12.50,6")


@pytest.mark.parametrize("sku", ["", "   ", "ABC,101", "missing"])
def test_get_product_rejects_invalid_or_unknown_sku(
    populated_inventory, simulate_input, capsys, sku
):
    original = populated_inventory.filename.read_bytes()
    simulate_input(sku)
    populated_inventory.get_product()

    assert_query_result(populated_inventory, capsys, original)


@pytest.mark.parametrize("sku", ["", "   ", "ABC,101"])
def test_update_product_rejects_invalid_sku(
    populated_inventory, simulate_input, assert_rejected, sku
):
    simulate_input(sku)
    populated_inventory.update_product()

    assert_rejected()


@pytest.mark.parametrize("threshold", ["-1", "abc", "1.5", ""])
def test_inventory_report_rejects_invalid_threshold(
    populated_inventory, simulate_input, capsys, threshold
):
    original = populated_inventory.filename.read_bytes()
    simulate_input(threshold)
    populated_inventory.get_inventory_report()

    assert_query_result(populated_inventory, capsys, original)


@pytest.mark.parametrize("keyword", ["", "   "])
def test_keyword_search_rejects_blank_keyword(
    populated_inventory, simulate_input, capsys, keyword
):
    original = populated_inventory.filename.read_bytes()
    simulate_input(keyword)
    populated_inventory.get_products_keyword()

    assert_query_result(populated_inventory, capsys, original)
