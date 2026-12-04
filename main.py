from datetime import date
from cli import parse_args
from tracker import add, list_e, summary, delete, edit, reindex, add_budget, list_budget, export_to_csv


def expenses():

    args = parse_args()

    # ADD
    if args.action == "add":
        mov_id, total_month, budget = add(args.description, args.amount, args.category)
        print(f"Expense added successfully: (ID: {mov_id})")
        if total_month > budget:
            print("-" * 42)
            print("⚠️  WARNING: You are exceeding your budget")
            print(f"  • Monthly budget  : ${budget:,.0f}".replace(",", "."))
            print(f"  • Monthly spent   : ${total_month:,.0f}".replace(",", "."))
            print(f"  • Over budget     : +${total_month - budget:,.0f}".replace(",", "."))
            print("-" * 42)


    # LIST
    if args.action == "list":
        list_e(args.category)

    # SUMMARY
    if args.action == "summary":
        total = summary(year=args.year, month=args.month, category=args.category)
        display_year = args.year if args.year is not None else date.today().year

        if args.month is not None:
            month_name = date(2000, args.month, 1).strftime("%B")
            print(f"Total expenses for {month_name} {display_year}: ${total}")
        else:
            print(f"Total expenses for {display_year}: ${total}")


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
                "You must specify at least one field to update (--date, --description, --amount, --category)"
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

    if args.action =="add_budget":
        add_budget(args.year, args.month, args.amount)

    if args.action == "list_budget":
        list_budget(args.year, args.month)

    # EXPORT
    if args.action == "export":
        result = export_to_csv()
        if  result == False:
            print(" - No data available")
        else:
         print(" - Expenses exported successfully")

if __name__ == "__main__":
    expenses()
