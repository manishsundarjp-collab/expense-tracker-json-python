# Expense Tracker 2.0

A beginner Python project that tracks personal expenses using **JSON file handling**. Users can add expenses, view saved records, and calculate their total spending. Expense data is saved to a JSON file so it can be accessed again when the program is restarted.

## Features

- Add new expenses
- Store expenses with name, amount, and category
- Save data using JSON
- Load previously saved expenses when the program starts
- View all recorded expenses
- Calculate total spending
- Simple menu-driven interface

## Technologies Used

- Python
- JSON
- File Handling
- `os` module

## Concepts Practiced

- Dictionaries
- Lists
- Conditional statements
- Loops
- User input
- File handling (`open`)
- JSON serialization and deserialization (`json.dump`, `json.load`)
- `os.path.exists()`
- Accumulator pattern

## How to Run

1. Clone this repository.
2. Open the project folder in VS Code.
3. Run the Python file:

```bash
python main.py
```

4. Choose an option from the menu.

## Data Storage

Expenses are stored in `expenses.json` using JSON format.

Example:

```json
[
    {
        "name": "Lunch",
        "amount": 150,
        "category": "Food"
    },
    {
        "name": "Bus",
        "amount": 40,
        "category": "Travel"
    }
]
```

## Project Purpose

This project was built to improve my Python programming skills by practicing dictionaries, lists, JSON, file handling, and building a practical command-line application.

## Future Improvements

- Repeating menu using `while` loop
- Filter expenses by category
- Input validation
- Monthly spending reports
- Improved user interface

---

**Author:** Python Learner
