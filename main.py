from datetime import date
from cli import parse_args
from tracker import add, list_e, summary, delete, edit, reindex


def expenses():

    args = parse_args()

    # ADD
    if args.action == "add":
        created_id = add(args.description, args.amount, args.category)
        print(f"Gasto agregado con éxito: (ID: {created_id})")

    # LIST
    if args.action == "list":
        list_e(args.category)

    # SUMMARY
    if args.action == "summary":
        if args.month is not None:
            month_number = args.month
            month_name = date(2000, month_number, 1).strftime("%B")

            print(f"Total expenses for {month_name}: ${summary(args.month, args.category)}")
        if args.month is None:
            print(f"Total expenses: ${summary(None, args.category)}")

    # DELETE
    if args.action == "delete":
        result = delete(args.id)
        if result is False:
            print("ID not found")
        if result is True:
            print("Expense deleted successfully")

    # EDIT
    if args.action == "edit":
        if args.date is None and args.description is None and args.amount is None and args.category is None:
            print(
                "Debe indicar almenos un campo a editar (--date, --description, --amount, --category)"
            )
        else:
            result = edit(
                args.id,
                args.date,
                args.description,
                args.amount,
                args.category
            )
            if result is True:
                print("Expense edited successfully")
            if result is False:
                print("ID not found")

    # REINDEX
    if args.action == "reindex":
        reindex()
        print("Expenses reindexed successfully")


if __name__ == "__main__":
    expenses()
