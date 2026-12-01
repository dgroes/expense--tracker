import json
import csv
import os
import argparse
from datetime import date

FILE_NAME = "expenses.json"


def movements_json():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, mode="r", encoding="utf-8") as f:
        return json.load(f)


def save_movements_json(expenses):
    with open(FILE_NAME, mode="w", encoding="utf-8") as f:
        json.dump(expenses, f, indent=4, ensure_ascii=False)


def expenses():

    parser = argparse.ArgumentParser(description="Expenses")

    # Subcomando
    subparsers = parser.add_subparsers(dest="action", help="Acción a implementar")

    # ADD
    parser_add = subparsers.add_parser("add", help="Añadir nuevo movimiento")
    parser_add.add_argument(
        "--description", required=True, type=str, help="Descripción de movimiento"
    )
    parser_add.add_argument(
        "--amount", required=True, type=int, help="Monto del movimiento"
    )

    # LIST
    parser_list = subparsers.add_parser("list", help="Listado de movimientos")

    # SUMARY
    parser_summary = subparsers.add_parser("summary", help="Sacar cuentas totales")
    parser_summary.add_argument(
        "--month", type=int, required=False, help="Mes del año actual"
    )

    # DELETE
    parser_delete = subparsers.add_parser("delete", help="Eliminar movimiento por 'ID'")
    parser_delete.add_argument(
        "--id", type=int, required=True, help="ID del registro a eliminar"
    )

    # EDIT
    parser_edit = subparsers.add_parser("edit", help="Editar un registro")
    parser_edit.add_argument(
        "--id", type=int, required=True, help="ID del registro a editar"
    )
    parser_edit.add_argument(
        "--date", type=str, required=False, help="Fecha a modificar"
    )
    parser_edit.add_argument(
        "--description", type=str, required=False, help="Descripción a modificar"
    )
    parser_edit.add_argument(
        "--amount", type=int, required=False, help="Monto a modificar"
    )

    # UPDATE ID (opcional) // Reindex: Reordenar índices
    parser_reindex = subparsers.add_parser(
        "reindex", help="Reindex expense IDs sequentially"
    )

    def assing_id():
        movements = movements_json()

        if not movements:
            return 1
        return movements[-1]["id"] + 1

    def add(description, amount):
        movements = movements_json()
        new_id = assing_id()
        movements.append(
            {
                "id": new_id,
                "date": date.today().isoformat(),
                "description": description,
                "amount": amount,
            }
        )
        save_movements_json(movements)
        return new_id

    def list_e():
        movements_list = movements_json()
        print(f"{'ID':<4} {'Date':<12} {'Description':<20} {'Amount':<8}")
        for m in movements_list:
            des = (
                m["description"][:16] + "..."
                if len(m["description"]) > 17
                else m["description"]
            )
            print(f"{m["id"]:<4} {m["date"]:<12} {des:<20} ${m["amount"]:<8}")

    def summary(month=None):

        # SUMMARY
        # expense-tracker summary
        summary_movements = []
        movements_list = movements_json()
        for m in movements_list:

            if month is not None:
                current_year = date.today().year
                m_date = date.fromisoformat(m["date"])

                if current_year == m_date.year:
                    if month == m_date.month:
                        summary_movements.append(m["amount"])
            else:
                summary_movements.append(m["amount"])

        return sum(summary_movements)

    def delete(id):
        movements = movements_json()
        new_movement = [m for m in movements if m["id"] != id]

        # Verificar si se borró algo. Si la lista es del lismo 'len()' que la inicial
        if len(new_movement) == len(movements):
            return False

        save_movements_json(new_movement)
        return True



    def edit(id, new_date=None, description=None, amount=None):
        result = False
        movements = movements_json()

        for m in movements:
            if m["id"] == id:
                result = True
                if new_date is not None:
                    m["date"] = new_date
                if description is not None:
                    m["description"] = description
                if amount is not None:
                    m["amount"] = amount

        if result:
            save_movements_json(movements)
        return result

    def reindex():
        # lectura inical del fichero, si hay id que de manera ascendente faltan,
        # por ejemplo: [1,2,4,7,9] no pasa nada
        # Si hay IDs repetidos se reemplazaran todos los IDs añadiendo de manera ascendente 1
        # en adelante en todas las filas
        movements = movements_json()
        counter = 1
        for m in movements:
            m["id"] = counter
            counter += 1
        save_movements_json(movements)

        """ with open("expenses.csv", mode="w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            counter = 1
            for row in rows:
                row[0] = counter
                counter += 1
                writer.writerow(row) """

    args = parser.parse_args()

    if args.action == "add":
        add(args.description, args.amount)
        last_id = assing_id()
        print(f"Gasto agregado con éxito: (ID: {last_id - 1})")
    if args.action == "list":
        list_e()
    if args.action == "summary":
        if args.month is not None:
            month_number = args.month
            month_name = date(2000, month_number, 1).strftime("%B")

            print(f"Total expenses for {month_name}: ${summary(args.month)}")
        if args.month is None:
            print(f"Total expenses: ${summary()}")

    if args.action == "delete":
        result = delete(args.id)
        if result is False:
            print("ID not found")
        if result is True:
            print("Expense deleted successfully")

    if args.action == "edit":
        if args.date is None and args.description is None and args.amount is None:
            print(
                "Debe indicar almenos un campo a editar (--date, --description o --amount)"
            )
        else:
            result = edit(
                args.id,
                args.date,
                args.description,
                args.amount,
            )
            if result is True:
                print("Expense edited successfully")
            if result is False:
                print("ID not found")
    if args.action == "reindex":
        reindex()
        print("Expenses reindexed successfully")


expenses()
