# Expense Tracker CLI

- https://roadmap.sh/projects/expense-tracker

A simple command-line interface (CLI) application built in Python to manage personal finances, track expenses, set monthly budgets, and export reports to CSV.

This project is a solution for the [Expense Tracker](https://roadmap.sh) challenge on roadmap.sh (`https://roadmap.sh`).

## Features

- **Manage Expenses:** Add, update, delete, and list all your expenses.
- **Categories:** Assign categories to expenses and filter lists by category.
- **Summaries:** View total expenses or filter summaries by a specific month.
- **Monthly Budgets:** Set a monthly budget and receive automatic warnings when overspending.
- **CSV Export:** Export all recorded expenses into a clean `.csv` file.
- **Persistent Storage:** Saves all expenses and budgets locally using JSON files.

## Requirements

- Python 3.8 or higher (uses only Python standard library modules: `argparse`, `json`, `csv`, `os`, `datetime`).

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com
   cd expense-tracker
   ```

2. Run the application directly using Python (no external dependencies required):
   ```bash
   python main.py --help
   ```

## Usage Examples

### Add an expense
```bash
python main.py add --description "Lunch" --amount 20 --category "Food"
```

### Update an expense
```bash
python main.py update --id 1 --amount 25 --description "Lunch & Coffee"
```

### Delete an expense
```bash
python main.py delete --id 1
```

### List expenses
```bash
# List all expenses
python main.py list

# Filter by category
python main.py list --category "Food"
```

### View summary
```bash
# Total summary
python main.py summary

# Summary for a specific month (e.g., December = 12)
python main.py summary --month 12
```

### Set a monthly budget
```bash
python main.py budget --month 12 --amount 500
```

### Export to CSV
```bash
python main.py export
```
