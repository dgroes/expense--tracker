import json
import os

FILE_NAME = "expenses.json"
FILE_BUDGET = "budgets.json"


# Movimientos
def movements_json():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, mode="r", encoding="utf-8") as f:
        return json.load(f)


def save_movements_json(expenses):
    with open(FILE_NAME, mode="w", encoding="utf-8") as f:
        json.dump(expenses, f, indent=4, ensure_ascii=False)


# Presupuestos
def budget_json():
    if not os.path.exists(FILE_BUDGET):
        return []
    with open(FILE_BUDGET, mode="r", encoding="utf-8") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []


def save_budgets_json(budgets):
    with open(FILE_BUDGET, mode="w", encoding="utf-8") as f:
        json.dump(budgets, f, indent=4, ensure_ascii=False)
