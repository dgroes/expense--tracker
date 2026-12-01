import json
import os

FILE_NAME = "expenses.json"


def movements_json():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, mode="r", encoding="utf-8") as f:
        return json.load(f)


def save_movements_json(expenses):
    with open(FILE_NAME, mode="w", encoding="utf-8") as f:
        json.dump(expenses, f, indent=4, ensure_ascii=False)
