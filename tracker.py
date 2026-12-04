from datetime import date
from storage import movements_json, save_movements_json, budget_json, save_budgets_json, csv_export, save_csv


def assing_id(listing:list):
    # movements = movements_json()

    if not listing:
        return 1
    return listing[-1]["id"] + 1


def add(description, amount, category=None):
    movements = movements_json()
    new_id = assing_id(movements)

    if category is None:
        category = "Uncategorized"

    movements.append(
        {
            "id": new_id,
            "date": date.today().isoformat(),
            "description": description,
            "amount": amount,
            "category": category,
        }
    )
    save_movements_json(movements)

    # Luego de que se añade sacar (sumar) el total del mes
    # Ese total del mes contrastarlo con el Budget establecido del mes
    # Si ya lo supero dar una advertencia, de que se está pasando el presupuesto
    summary_movements = []
    new_movements = movements
    c_date = date.today()
    print(c_date)

    for s in new_movements:
        s_date = date.fromisoformat(s["date"])
        if s_date.month == c_date.month:
            summary_movements.append(s["amount"])

    total = sum(summary_movements)
    budget = 0

    budget_list = budget_json()

    for b in budget_list:
        if b["year"] == c_date.year:
            if b["month"] == c_date.month:
                budget = b["amount"]

    return new_id, total, budget



def list_e(category=None):

    movements_list = movements_json()
    if not category == None:
        movements_list = [m for m in movements_list if m["category"] == category]

    header = f"{'ID':<4} {'Date':<12} {'Description':<20} {'Amount':<10} {'Category':<16}"
    print(header)
    print("-" * len(header)) 
    for m in movements_list:
        if category is not None:
            m["category"] == category.lower()
        des = (
            m["description"][:16] + "..."
            if len(m["description"]) > 17
            else m["description"]
        )
        print(
            f"{m["id"]:<4} {m["date"]:<12} {des:<20} ${m["amount"]:<9} {m["category"]:<16}"
        )


def summary(year=None, month=None, category=None):
    # si year es None, se usa el año actual por defecto
    target_year = year if year is not None else date.today().year
    
    movements_list = movements_json()

    # filtrar por categoría si hay una
    if category is not None:
        movements_list = [m for m in movements_list if m["category"] == category]

    summary_movements = []
    for m in movements_list:
        m_date = date.fromisoformat(m["date"])

        # verificar que coincida el año
        if m_date.year == target_year:
            # Si month es None, se usa todo el año. Si no, se exige que coincida el mes.
            if month is None or m_date.month == month:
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


def edit(id, new_date=None, description=None, amount=None, category=None):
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
            if category is not None:
                m["category"] = category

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


def add_budget(year, month, amount):
    budgets = budget_json()
    new_id = assing_id(budgets)

    budgets.append(
        {
            "id": new_id,
            "year": year,
            "month": month,
            "amount": amount,
            "created_at": date.today().isoformat(),
        }
    )
    save_budgets_json(budgets)

def list_budget(year, month):
    expenses = summary(year, month)
    budget_list = [b for b in budget_json() if b["month"] == month]


    """ 
    {"year": 2026, "month": 12, "amount": 200000}, # índice 0 (el más viejo)
    {"year": 2026, "month": 12, "amount": 300000}  # índice -1 (el más reciente)

    Con: "budget = budget_list[-1]["amount"] if budget_list else 0" es: 
        ``Dame el último diccionario que se guardó en la lista" (el de 300000``
    """
    budget = budget_list[-1]["amount"] if budget_list else 0
    balance = budget - expenses

    # formateo
    fmt_budget = f"${budget:,.0f}"
    fmt_expenses = f"${expenses:,.0f}"
    fmt_balance = f"${abs(balance):,.0f}"

    if balance < 0:
        fmt_balance = f"-{fmt_balance}"

    header_year = f"/{year}" if year else ""
    print(f"\n=== BUDGET SUMMARY ({month:02d}{header_year}) ===")
    print(f"{'Budget:':<15} {fmt_budget:>12}")
    print(f"{'Expenses:':<15} {fmt_expenses:>12}")
    print("-" * 28)
    print(f"{'Remaining:':<15} {fmt_balance:>12}")

    # alertas
    if budget == 0:
        print("\n⚠️  No budget set for this month.")
    elif balance < 0:
        print("\n🚨 Warning: You have exceeded your budget!")
    else:
        percentage = (expenses / budget) * 100
        print(f"\n📊 You have used {percentage:.1f}% of your budget.")

def export_to_csv():
    movements = movements_json()

    # si está vacio
    if not movements:
        return False
    
    expenses = []
    headers = list(movements[0].keys())

    for mov in movements:
        values = list(mov.values())
        expenses.append(values)
    
    return save_csv(expenses, headers)
