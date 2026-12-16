from decimal import Decimal

import pytest

from inventory import InventoryManagement


@pytest.mark.parametrize("existing", [False, True])
def test_missing_file_starts_empty(tmp_path, existing, capsys):
    path = tmp_path / "inventory.txt"
    if existing:
        path.touch()

    inventory = InventoryManagement(path)
    inventory.get_all_products()

    message = capsys.readouterr().out.lower()
    assert "empty" in message
    assert "error" not in message


def test_loads_valid_products(tmp_path):
    path = tmp_path / "products.txt"
    path.write_text("a,Pen,0.01,7\nB,Book,0,0\n", encoding="utf-8")
    inventory = InventoryManagement(path)

    pen = inventory.find_product("A")
    assert (pen.sku, pen.name) == ("A", "Pen")
    assert isinstance(pen.price, Decimal)
    assert pen.price == Decimal("0.01")
    assert isinstance(pen.quantity, int)
    assert pen.quantity == 7
    book = inventory.find_product("B")
    assert (book.name, book.price, book.quantity) == ("Book", Decimal("0"), 0)


@pytest.mark.parametrize(
    "bad_record",
    [
        "X,Pen,1",
        "X,Pen,Blue,1,2",
        "   ,Pen,1,2",
        "X,   ,1,2",
        "X,Pen,-0.01,2",
        "X,Pen,abc,2",
        "X,Pen,,2",
        "X,Pen,NaN,2",
        "X,Pen,sNaN,2",
        "X,Pen,Infinity,2",
        "X,Pen,-Infinity,2",
        "X,Pen,1,-1",
        "X,Pen,1,1.5",
        "X,Pen,1,abc",
        "X,Pen,1,",
    ],
)
def test_invalid_file_records_are_skipped(tmp_path, capsys, bad_record):
    path = tmp_path / "products.txt"
    path.write_text(f"A,Book,3,1\n{bad_record}\nB,Mug,4,2\n", encoding="utf-8")
    original = path.read_bytes()

    inventory = InventoryManagement(path)

    assert "error" in capsys.readouterr().out.lower()
    inventory.get_all_products()
    assert capsys.readouterr().out.splitlines() == ["A,Book,3,1", "B,Mug,4,2"]
    assert path.read_bytes() == original


@pytest.mark.parametrize("duplicate", ["A", "a"])
def test_duplicate_file_skus_keep_first_record(tmp_path, capsys, duplicate):
    path = tmp_path / "products.txt"
    path.write_text(f"A,Book,3,1\n{duplicate},Pen,9,5\n", encoding="utf-8")
    original = path.read_bytes()

    inventory = InventoryManagement(path)

    assert "duplicate" in capsys.readouterr().out.lower()
    product = inventory.find_product("A")
    assert (product.name, product.price, product.quantity) == ("Book", Decimal("3"), 1)
    inventory.get_all_products()
    assert capsys.readouterr().out.splitlines() == ["A,Book,3,1"]
    assert path.read_bytes() == original


def test_save_and_reload_preserves_products(empty_inventory, simulate_input):
    simulate_input("A", "Café Mug", "8.95", "3")
    empty_inventory.add_product()
    simulate_input("B", "Tea", "2.50", "0")
    empty_inventory.add_product()
    empty_inventory.save_to_file()

    path = empty_inventory.filename
    assert path.read_text(encoding="utf-8").splitlines() == [
        "A,Café Mug,8.95,3",
        "B,Tea,2.50,0",
    ]
    saved = InventoryManagement(path)
    mug = saved.find_product("A")
    assert (mug.name, mug.price, mug.quantity) == ("Café Mug", Decimal("8.95"), 3)
    tea = saved.find_product("B")
    assert (tea.name, tea.price, tea.quantity) == ("Tea", Decimal("2.50"), 0)


def test_separate_output_preserves_input(tmp_path, simulate_input):
    source = tmp_path / "source.txt"
    target = tmp_path / "updated.txt"
    source.write_text("A,Book,3,1\n", encoding="utf-8")
    original = source.read_bytes()
    inventory = InventoryManagement(source, output_file=target)

    simulate_input("B", "Pen", "1.25", "2")
    inventory.add_product()

    assert source.read_bytes() == original
    assert target.read_text(encoding="utf-8").splitlines() == [
        "A,Book,3,1",
        "B,Pen,1.25,2",
    ]


def test_save_reports_missing_directory(tmp_path, capsys):
    source = tmp_path / "source.txt"
    source.write_text("A,Book,3,1\n", encoding="utf-8")
    original = source.read_bytes()
    target = tmp_path / "missing" / "output.txt"
    inventory = InventoryManagement(source, output_file=target)

    inventory.save_to_file()

    message = capsys.readouterr().out.lower()
    assert "error" in message
    assert "success" not in message
    assert not target.exists()
    assert source.read_bytes() == original
    inventory.get_all_products()
    assert capsys.readouterr().out.splitlines() == ["A,Book,3,1"]
