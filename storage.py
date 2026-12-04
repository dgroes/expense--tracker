import json
import os
import csv

FILE_NAME = "expenses.json"
FILE_BUDGET = "budgets.json"


# Movimientos
def movements_json():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, mode="r", encoding="utf-8") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []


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


# CSV
def csv_export():
    filename = "expenses.csv"

    # Si no existe se crea
    if not os.path.exists(filename):
        with open(filename, mode="w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            # Opcional: escribe aquí los nombres de tus columnas
            writer.writerow(["fecha", "categoria", "monto"])
        return []

    # Si ya existe, lo leemos normalmente
    with open(filename, mode="r", encoding="utf-8") as f:
        try:
            return list(csv.reader(f))
        except Exception:
            return []


def save_csv(data, headers):
    # Verifica si el archivo existe antes de abrirlo en modo 'a'

    filename = "expenses.csv"

    existe = os.path.exists(filename)

    with open(filename, mode="w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f, delimiter=";")

        # añadir ecabezados
        writer.writerow(headers)

        writer.writerows(data)
