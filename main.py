import csv
import argparse
from datetime import date
from typing import Optional


def movements_csv():
    expenses = []
    with open("expenses.csv", newline="", encoding="utf-8") as file:
        spamreader = csv.reader(file, delimiter=",")
        for row in spamreader:
            expenses.append(row)
    return expenses


def add_movements_csv(movement):
    with open("expenses.csv", mode="a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(movement)


def expenses():

    movement = []

    parser = argparse.ArgumentParser(description="Expenses")
    # parser.add_argument("archivo", help="Ruta del archivo de entrada")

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
        "--amount", type=str, required=False, help="Monto a modificar"
    )

    # UPDATE ID (opcional) // Reindex: Reordenar índices
    parser_reindex = subparsers.add_parser(
        "reindex", help="Reindex expense IDs sequentially"
    )

    def assing_id():
        movements = movements_csv()

        if not movements:
            return 1
        else:
            last_row = movements[-1]
            last_id = int(last_row[0])

            return last_id + 1

    def add(description, amount):
        # ADD
        # expense-tracker add --description "Lunch" --amount 20
        today = date.today()
        id = assing_id()
        movement.extend(
            [
                id,
                today,
                description,
                amount,
            ]
        )

        add_movements_csv(movement)

    def list_e():
        movements_list = movements_csv()
        print(f"{'ID':<4} {'Date':<12} {'Description':<20} {'Amount':<8}")
        for m in movements_list:
            des = m[2][:16] + "..." if len(m[2]) > 17 else m[2]
            print(f"{m[0]:<4} {m[1]:<12} {des:<20} ${m[3]:<8}")

    #
    def summary(month=None):

        # SUMMARY
        # expense-tracker summary
        summary_movements = []
        movements_list = movements_csv()
        for m in movements_list:

            if month is not None:
                ano_en_curso = date.today().year
                fecha = date.fromisoformat(m[1])
                mes = fecha.month
                if ano_en_curso == fecha.year:
                    if month == fecha.month:
                        summary_movements.append(int(m[3]))
            else:
                summary_movements.append(int(m[3]))
            # print(f"{type(fecha)} - {fecha} {mes} {ano_en_curso}")

        return sum(summary_movements)

    def delete(id):
        result = False
        target_id = int(id)

        with open("expenses.csv", mode="r", newline="", encoding="utf-8") as file:
            rows = list(csv.reader(file))

        with open("expenses.csv", mode="w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            for row in rows:
                if not row:
                    continue
                if int(row[0]) == target_id:
                    result = True
                else:
                    writer.writerow(row)

        return result

    def edit(id, date=None, description=None, amount=None):
        result = False
        target_id = int(id)  # Obligatorio

        with open("expenses.csv", mode="r", newline="", encoding="utf-8") as file:
            rows = list(csv.reader(file))

        with open("expenses.csv", mode="w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            for row in rows:
                if not row:
                    continue
                if int(row[0]) == target_id:
                    result = True
                    if date is not None:
                        row[1] = date
                    if description is not None:
                        row[2] = description
                    if amount is not None:
                        row[3] = amount
                writer.writerow(
                    row
                )  # <- fuera del 'if/else' para escribir todas las filas
        return result

    def reindex():
        # lectura inical del fichero, si hay id que de manera ascendente faltan,
        # por ejemplo: [1,2,4,7,9] no pasa nada
        # Si hay IDs repetidos se reemplazaran todos los IDs añadiendo de manera ascendente 1
        # en adelante en todas las filas
        with open("expenses.csv", mode="r", newline="", encoding="utf-8") as file:
            rows = list(csv.reader(file))

        with open("expenses.csv", mode="w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            counter = 1
            for row in rows:
                row[0] = counter
                counter += 1
                writer.writerow(row)

    args = parser.parse_args()

    if args.action == "add":
        add(args.description, args.amount)
        last_id = assing_id()
        print(f"Gasto agregado con éxito: (ID: {last_id - 1})")
    if args.action == "list":
        print(list_e())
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
                id=args.id,
                date=args.date,
                description=args.description,
                amount=args.amount,
            )
            if result is True:
                print("Expense edited successfully")
            if result is False:
                print("ID not found")
    if args.action == "reindex":
        reindex()
        print("Expenses reindexed successfully")

    # print(edit(1, "2026-11-12", "Sueldo: Mirador", 280000))


expenses()
