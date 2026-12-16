import pytest

from inventory import InventoryManagement


@pytest.fixture
def empty_inventory(tmp_path):
    return InventoryManagement(tmp_path / "inventory.txt")


@pytest.fixture
def populated_inventory(tmp_path):
    path = tmp_path / "inventory.txt"
    path.write_text(
        "P1,Zebra Mouse,12.50,6\n"
        "P2,apple Watch,35.00,0\n"
        "P3,Bluetooth Mouse,20.00,5\n"
        "P4,Keyboard,15.00,4\n",
        encoding="utf-8",
    )
    return InventoryManagement(path)


@pytest.fixture
def simulate_input(monkeypatch):
    def supply(*answers):
        responses = iter(answers)

        def read_answer(prompt=""):
            try:
                return next(responses)
            except StopIteration:
                pytest.fail(f"Unexpected input prompt: {prompt}")

        monkeypatch.setattr("builtins.input", read_answer)

    return supply


@pytest.fixture
def assert_rejected(populated_inventory, capsys):
    """Compare the public listing and file with the original normalized records."""
    inventory = populated_inventory
    original = inventory.filename.read_bytes()

    def check():
        assert "error" in capsys.readouterr().out.lower()
        inventory.get_all_products()
        assert capsys.readouterr().out.splitlines() == original.decode("utf-8").splitlines()
        assert inventory.filename.read_bytes() == original

    return check
