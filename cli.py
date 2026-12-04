import argparse


def parse_args():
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
    parser_add.add_argument(
        "--category", required=False, type=str, help="Categoría del movimiento"
    )

    # LIST
    parser_list = subparsers.add_parser("list", help="Listado de movimientos")
    parser_list.add_argument(
        "--category"
    )

    # SUMARY
    parser_summary = subparsers.add_parser("summary", help="Sacar cuentas totales")
    parser_summary.add_argument(
        "--month", type=int, required=False, help="Mes del año"
    )
    parser_summary.add_argument(
        "--year", type=int, required=False, help="Año"
    )
    parser_summary.add_argument(
        "--category", type=str, required=False, help="Total de categorías"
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
    parser_edit.add_argument(
        "--category", type=str, required=False, help="Categoría a modificar"
    )

    # REINDEX (Extra: Propio) // Reindex: Reordenar índices
    parser_reindex = subparsers.add_parser(
        "reindex", help="Reindex expense IDs sequentially"
    )

    # BUDGET
    parser_budget = subparsers.add_parser(
        "add_budget", help="Set a monthly budget"
    )
    parser_budget.add_argument(
        "--year", type=int, required=True, help="Year of budget"
    )
    parser_budget.add_argument(
        "--month", type=int, required=True, help="Year of budget"
    )
    parser_budget.add_argument(
        "--amount", type=int, required=True, help="Budget"
    )

    parser_budget_list = subparsers.add_parser(
        "list_budget", help="List of budger monthly"
    )
    parser_budget_list.add_argument(
        "--year", type=int, required=True, help="Year of budget"
    )
    parser_budget_list.add_argument(
        "--month", type=int, required=True, help="Year of budget"
    )

    # EXPORT
    parser_export = subparsers.add_parser(
        "export", help="Export expenses to CSV)"
    )

    return parser.parse_args()
