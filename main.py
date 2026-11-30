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


def delete_id_repetidos():
    pass
    # lectura inical del fichero, si hay id que de manera ascendente faltan,
    # por ejemplo: [1,2,4,7,9] no pasa nada
    # Si hay IDs repetidos se reemplazaran todos los IDs añadiendo de manera ascendente 1
    # en adelante en todas las filas


def expenses():

    print("Expense Track💰")
    movement = []

    parser = argparse.ArgumentParser(description="Expenses")
    # parser.add_argument("archivo", help="Ruta del archivo de entrada")

    # Subcomando
    subparsers = parser.add_subparsers(dest="action", help="Acción a implementar")
    parser_add = subparsers.add_parser("add", help="Añadir nuevo movimiento")
    parser_add.add_argument(
        "--descripcion", required=True, type=str, help="Descripción de movimiento"
    )
    parser_add.add_argument(
        "--monto", required=True, type=int, help="Monto del movimiento"
    )

    parser_list = subparsers.add_parser("list", help="Listado de movimientos")

    parser_summary = subparsers.add_parser("summary", help="Sacar cuentas totales")
    parser_summary.add_argument(
        "--mes", type=int, help="Mes del año actual"
    )


    parser_delete = subparsers.add_parser("delete", help="Eliminar movimiento por 'ID'")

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

    def list():
        movements_list = movements_csv()
        print(f"{'ID':<4} {'Date':<12} {'Description':<14} {'Amount':<8}")
        for m in movements_list:
            des = m[2][:10] + "..." if len(m[2]) > 11 else m[2]
            print(f"{m[0]:<4} {m[1]:<12} {des:<14} ${m[3]:<8}")

    # 
    def summary(month: Optional[int]):

        # SUMMARY
        # expense-tracker summary
        summary_month = []
        movements_list = movements_csv()
        for m in movements_list:
            ano_en_curso = date.today().year
            fecha = date.fromisoformat(m[1])
            mes = fecha.month
            if ano_en_curso == fecha.year:
                if month == fecha.month:
                    summary_month.append(int(m[3]))

            # print(f"{type(fecha)} - {fecha} {mes} {ano_en_curso}")

        return sum(summary_month)

        

    def delete():
        # DELETE
        # expense-tracker delete --id 2
        pass

    args = parser.parse_args()

    if args.action == "add":
        add(args.descripcion, args.monto)
        last_id = assing_id()
        print(f"Gasto agregado con éxito: (ID: {last_id - 1})")
    if args.action == "list":
        print(list())
    if args.action == "summary":

        month_number = args.mes
        month_name = date(2000, month_number, 1).strftime("%B")

        print(f"Total expenses for {month_name}: ${summary(args.mes)}")


expenses()
