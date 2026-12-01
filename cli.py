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

    # REINDEX (opcional) // Reindex: Reordenar índices
    parser_reindex = subparsers.add_parser(
        "reindex", help="Reindex expense IDs sequentially"
    )

    return parser.parse_args()
