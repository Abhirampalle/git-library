# Book Inventory Manager

## Overview
The Book Inventory Manager is a Python application designed to help users manage their book collections efficiently. It provides functionalities to add, search, delete books, generate reports, and handle bulk uploads and downloads of book data.

## Features
- **Add Book**: Easily add new books to the inventory with details such as title, author, ISBN, price, and status.
- **Search Book**: Search for books in the inventory using keywords related to title, author, or ISBN.
- **Delete Book**: Remove books from the inventory by providing the ISBN.
- **Generate Report**: Create a report of all books in the inventory.
- **Bulk Upload**: Upload multiple books at once using a CSV file.
- **Bulk Download**: Export the inventory data to a CSV file for backup or sharing.

## Project Structure
```
book_inventory_manager
├── src
│   ├── main.py               # Entry point of the application
│   ├── inventory_utils.py    # Utility functions for inventory management
│   ├── bulk_utils.py         # Utility functions for bulk operations
│   └── __init__.py           # Marks the directory as a Python package
├── tests
│   ├── test_inventory_utils.py # Unit tests for inventory utilities
│   ├── test_bulk_utils.py      # Unit tests for bulk utilities
│   └── __init__.py             # Marks the tests directory as a Python package
├── requirements.txt           # Project dependencies
└── README.md                  # Documentation for the project
```

## Installation
1. Clone the repository:
   ```
   git clone <repository-url>
   ```
2. Navigate to the project directory:
   ```
   cd book_inventory_manager
   ```
3. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

## Usage
To run the Book Inventory Manager, execute the following command:
```
python src/main.py
```
Follow the on-screen instructions to interact with the inventory system.

## Contributing
Contributions are welcome! Please feel free to submit a pull request or open an issue for any suggestions or improvements.