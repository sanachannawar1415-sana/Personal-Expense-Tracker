# Personal Expense Tracker (Python)

A beginner-friendly command-line project for recording and reviewing daily expenses.

## Features
- Add an expense with a date, category, description, and amount
- View all saved expenses
- Calculate total spending
- Summarize spending by category
- Save records in `expenses.csv` so they remain available after the program closes
- Validate numeric amounts and reject non-positive values

## Requirements
- Python 3
- No external libraries required

## How to run
1. Download or clone this repository.
2. Open a terminal in this folder.
3. Run:

   ```bash
   python main.py
   ```

   On some Windows systems, use `py main.py`.

4. Follow the menu displayed in the terminal.

## Files
- `main.py` — application code
- `expenses.csv` — created automatically when the program runs

## Concepts used
Python functions, loops, conditionals, input validation, exception handling, file handling, and the built-in `csv` module.

## Example
Choose option 1 and enter:
- Category: Food
- Description: Lunch
- Amount: 120

The program saves the record and includes it in the total and category summaries.
