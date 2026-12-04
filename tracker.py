from datetime import date
from storage import movements_json, save_movements_json


def assing_id():
    movements = movements_json()

    if not movements:
        return 1
    return movements[-1]["id"] + 1


def add(description, amount, category=None):
    movements = movements_json()
    new_id = assing_id()
    
    if category is None: category = "Uncategorized"

    movements.append(
        {
            "id": new_id,
            "date": date.today().isoformat(),
            "description": description,
            "amount": amount,
            "category": category
        }
    )
    save_movements_json(movements)
    return new_id


def list_e(category= None):
    
    movements_list = movements_json()
    if not category == None:
        movements_list = [m for m in movements_list if m["category"] == category]
    
    print(f"{'ID':<4} {'Date':<12} {'Description':<20} {'Amount':<9} {'Category':<16}")
    for m in movements_list:
        if category is not None:
            m["category"] == category.lower()
        des = (
            m["description"][:16] + "..."
            if len(m["description"]) > 17
            else m["description"]
        )
        print(f"{m["id"]:<4} {m["date"]:<12} {des:<20} ${m["amount"]:<9} {m["category"]:<16}")


def summary(month=None, category=None):

    # SUMMARY
    # expense-tracker summary
    summary_movements = []
    movements_list = movements_json()
    if not category == None:
        movements_list = [m for m in movements_list if m["category"] == category]
        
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
