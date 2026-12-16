# Product Inventory Management

![Python Inventory Management System](assets/inventory-management-thumbnail.png)

A Python command-line application for managing product inventory,
with persistent file storage, product search, input validation,
and low-stock reporting.

This project demonstrates object-oriented programming, data
management, exception handling, and iterative software development
through a practical business application.

## Features

- **Product management:** Add, update, remove, and retrieve
  products using stock keeping units (SKUs).
- **Persistent storage:** Load and save inventory using
  comma-separated text files.
- **Product search:** Find products by SKU or case-insensitive
  keyword matching.
- **Inventory listing:** Display all products or sort them
  alphabetically by name.
- **Low-stock reporting:** Identify products with quantities
  at or below a user-defined threshold.
- **Input validation:** Validate product identifiers, names,
  prices, quantities, and imported records.
- **Flexible file handling:** Specify separate input and
  output files through command-line arguments.

## Technologies and Concepts

- Python 3
- Object-oriented programming
- File I/O and data persistence
- Exception handling
- Input and data validation
- Decimal arithmetic for monetary values
- Type annotations
- Command-line interfaces
- Git and GitHub
- Automated regression testing with pytest
- Test fixtures, mocking, and parameterized testing
- Statement and branch coverage analysis with pytest-cov
- AI-assisted software development with OpenAI Codex

The application uses only the Python standard library and requires no
third-party runtime dependencies. Automated testing requires the development
dependencies listed in `requirements-dev.txt`.

## Getting Started

### Prerequisites

- Python 3.10 or later
- Git (optional, for cloning the repository)

### Installation

Clone the repository:

```bash
git clone https://github.com/dtshiflett/Inventory-Management.git
cd Inventory-Management
```

### Running the Application

Run using the default inventory file (`inventory.txt`):

```bash
python inventory.py
```

Specify a custom inventory file:

```bash
python inventory.py products.txt
```

Specify separate input and output files:

```bash
python inventory.py products.txt updated_products.txt
```

Using separate input and output files allows the original
inventory data to be preserved while changes are written
to a different file.

If the input file does not exist, the application starts
with an empty inventory.

## Example Usage

The application provides an interactive command-line menu:

```text
1. Add product
2. Remove product
3. Get product by SKU
4. Get products by keyword
5. List all products
6. List all products sorted by name
7. Update product
8. Low stock report
9. Quit

Choose an option (1-9):
```

### Inventory File Format

Each product is represented by a comma-separated record
containing four fields:

| Field | Description |
|-------|-------------|
| SKU | Product identifier, stored in uppercase |
| Name | Product name |
| Price | Non-negative monetary value |
| Quantity | Non-negative whole number |

Example inventory data:

```csv
ABC-101,Wireless Mouse,24.99,35
ABC-102,Mechanical Keyboard,89.99,12
ABC-103,USB-C Hub,39.99,5
ABC-104,External SSD,109.99,8
ABC-105,Webcam,49.99,0
```

Product names and SKUs cannot contain commas because
commas are used as field delimiters.

## Application Design

The current implementation consists of two primary classes:

| Class | Responsibility |
|-------|----------------|
| `Product` | Represents an individual inventory item and its associated data. |
| `InventoryManagement` | Manages inventory operations, validation, file persistence, and reporting. |

The application uses Python's Decimal class for monetary values to avoid the
rounding limitations associated with binary floating-point arithmetic.

Product data is maintained in memory and persisted to
a text file when changes are made.

## Development Approach

This project is being developed incrementally, with an
emphasis on correctness, maintainability, and testability.

The initial implementation established the core inventory
management functionality. Subsequent revisions have focused
on improving data validation, error handling, Python version
compatibility, and file processing.

## Automated Testing

The pytest regression suite uses 28 test functions to generate 82 individual
test cases. **All 82 passed** in the latest run on Python 3.12.14.

The suite checks numeric input validation, duplicate SKUs, inventory operations,
search, sorting, low-stock reports, file persistence, and error handling.
It also checks that rejected operations preserve inventory in memory and on disk.

Shared pytest fixtures create sample inventories. Parameterized tests apply
the same checks to multiple inputs. The `monkeypatch` fixture simulates keyboard
input, `capsys` captures printed output, and `tmp_path` isolates inventory files
in a temporary directory for each test.

### Running Tests

From the repository root, preferably in an activated virtual environment,
install the development dependencies (`pytest` and `pytest-cov`).

```bash
python -m pip install -r requirements-dev.txt
```

Run the complete suite.

```bash
python -m pytest -v
```

Run the suite with statement and branch coverage and list uncovered lines.

```bash
python -m pytest --cov=inventory --cov-branch --cov-report=term-missing -v
```

### Test Coverage

| Scope | Statements | Measured branches | Combined |
|-------|-----------:|------------------:|---------:|
| `inventory.py` | 81.56% | 77.68% | 80.34% |
| `InventoryManagement` methods | 100% | 100% | 100% |

The remaining uncovered code handles the interactive menu and command-line
entry point. Full class coverage means the tests exercised every executable
statement and measured branch destination in those methods. It does not
guarantee correctness for every input, sequence of operations, or file error.

## AI-Assisted Development

I developed the original application and implemented the initial bug fixes. I then used the automated testing milestone as a hands-on opportunity to explore agentic software development with OpenAI Codex Cloud.

I established the testing requirements, reviewed and approved the proposed test strategy, defined implementation constraints, reviewed the generated code, and evaluated test execution and coverage results.

Under my direction, Codex analyzed the application, generated the approved regression tests, executed the test suite, and produced coverage reports. I used those reports to identify meaningful gaps in behavioral testing and direct a second testing increment.

Throughout the process, I maintained control over implementation scope and approval decisions, prioritizing correctness, maintainability, and meaningful test coverage over achieving an arbitrary coverage percentage.

## Future Improvements

### Testing and Reliability

- [ ] Add selective command-line integration tests for argument handling, menu navigation, and saving on exit.
- [ ] Write failing regression tests for stale data after reload and attempts to save to a directory, then fix both defects.
- [ ] Expand validation and boundary-condition testing.
- [ ] Run the automated test suite through GitHub Actions.

### Architecture and Maintainability

- [ ] Separate inventory logic, file persistence, and user interaction.
- [ ] Improve error messages and diagnostic reporting.

### Expanded Functionality

- [ ] Explore SQLite as an alternative storage mechanism.
- [ ] Explore a REST API.

## Author

**Danyell Shiflett**

[GitHub](https://github.com/dtshiflett) | [LinkedIn](https://www.linkedin.com/in/danyell-shiflett/)
