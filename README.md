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

The application uses only the Python standard library and
requires no third-party dependencies.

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

The application uses Python's `Decimal` class to represent
monetary values rather than relying exclusively on
binary floating-point arithmetic.

Product data is maintained in memory and persisted to
a text file when changes are made.

## Development Approach

This project is being developed incrementally, with an
emphasis on correctness, maintainability, and testability.

The initial implementation established the core inventory
management functionality. Subsequent revisions have focused
on improving data validation, error handling, Python version
compatibility, and file processing.

Future development will focus on separating application
responsibilities and establishing automated regression tests
before introducing additional functionality.

## Planned Enhancements

- [ ] Separate command-line interaction from business logic
- [ ] Modularize product management and file persistence
- [ ] Add automated unit and integration tests using pytest
- [ ] Expand validation and boundary-condition testing
- [ ] Improve error handling and diagnostic reporting
- [ ] Configure continuous integration using GitHub Actions
- [ ] Explore SQLite as an alternative storage mechanism
- [ ] Explore a REST API interface

### AI-Assisted Development

As part of the project's continued development, I plan to
explore AI-assisted software engineering tools, including
Claude Code and OpenAI Codex, to support:

- Code analysis and architectural refactoring
- Automated test generation
- Identification of defects and edge cases
- Code quality and maintainability improvements
- Technical documentation
- Code review and validation

The goal is to evaluate how AI-assisted development can
improve developer productivity and software quality while
maintaining human oversight, engineering judgment, and
responsibility for code correctness.

AI-generated changes will be reviewed, tested, and committed
incrementally to maintain a transparent development history.

## Author

**Danyell Shiflett**

[GitHub](https://github.com/dtshiflett) | [LinkedIn](https://www.linkedin.com/in/danyell-shiflett/)
