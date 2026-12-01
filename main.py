from datetime import date
from cli import parse_args
from tracker import add, list_e, summary, delete, edit, reindex


def expenses():

    args = parse_args()

    if args.action == "add":
        created_id = add(args.description, args.amount)
        print(f"Gasto agregado con éxito: (ID: {created_id})")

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


if __name__ == "__main__":
    expenses()