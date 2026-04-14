import json
from pathlib import Path

file_path = Path(__file__)
base_dir = file_path.parent
db_path = base_dir / 'database.json'

def read_data():
    try:
        with open(db_path, 'r') as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):\
        return {}

def write_data(content, file=db_path):
    with open(file, 'w') as f:
        json.dump(content, f, indent=4)

def add_section(key, value):
    content = read_data()
    content[key] = value
    write_data(content)

def add_snack_item(name, category, price):
    content = read_data()
    if "snacks" in content:
        new_id = len(content["snacks"]) + 1
        entry = {
            "snack_id": new_id,
            "name": name,
            "category": category,
            "price": price
        }
        content["snacks"].append(entry)
    else:
        print("Missing snacks key.")
    write_data(content)

def add_student_entry(name, grade):
    content = read_data()
    if "students" in content:
        new_id = len(content["students"]) + 1
        entry = {
            "student_id": new_id,
            "name": name,
            "grade_level": grade
        }
        content["students"].append(entry)
    else:
        print("Missing students key.")
    write_data(content)

def record_sale(student_id, snack_id, qty, total, date, day):
    content = read_data()
    if "sales" in content:
        new_id = len(content["sales"]) + 1
        entry = {
            "sale_id": new_id,
            "student_id": student_id,
            "snack_id": snack_id,
            "quantity": qty,
            "total_price": total,
            "date": date,
            "day": day
        }
        content["sales"].append(entry)
    else:
        print("Missing sales key.")
    write_data(content)

def display_all():
    print(read_data())

def show_chip_snacks():
    content = read_data()
    print("\nChip category snacks:")
    if "snacks" in content:
        for item in content["snacks"]:
            if item["category"] == "chips":
                print(item)
    else:
        print("Missing snacks key.")

def show_sales_by_grade10():
    content = read_data()
    print("\nTransactions from Grade 10:")
    if "sales" in content and "students" in content:
        ids = [s["student_id"] for s in content["students"] if s["grade_level"] == 10]
        for sale in content["sales"]:
            if sale["student_id"] in ids:
                print(sale)
    else:
        print("Missing required keys.")

def total_items_today():
    content = read_data()
    print("Total sold today: ", end="")
    if "sales" in content:
        total = sum(s["quantity"] for s in content["sales"] if s["date"] == "2026-03-16")
        print(total)
    else:
        print("Missing sales key.")

def change_snack_price(snack_id, new_price):
    content = read_data()
    if "snacks" in content:
        for item in content["snacks"]:
            if item["snack_id"] == snack_id:
                item["price"] = new_price
    else:
        print("Missing snacks key.")
    write_data(content)

def change_student_grade(student_id, new_grade):
    content = read_data()
    if "students" in content:
        for s in content["students"]:
            if s["student_id"] == student_id:
                s["grade_level"] = new_grade
    else:
        print("Missing students key.")
    write_data(content)

def change_sale_qty(sale_id, new_qty):
    content = read_data()
    if "sales" in content:
        for s in content["sales"]:
            if s["sale_id"] == sale_id:
                s["quantity"] = new_qty
    else:
        print("Missing sales key.")
    write_data(content)

def delete_snack(snack_id):
    content = read_data()
    if "snacks" in content:
        content["snacks"] = [s for s in content["snacks"] if s["snack_id"] != snack_id]
    write_data(content)

def delete_student(student_id):
    content = read_data()
    if "students" in content:
        content["students"] = [s for s in content["students"] if s["student_id"] != student_id]
    write_data(content)

def delete_sale(sale_id):
    content = read_data()
    if "sales" in content:
        content["sales"] = [s for s in content["sales"] if s["sale_id"] != sale_id]
    write_data(content)

def top_snack():
    content = read_data()
    if "sales" in content and "snacks" in content:
        count_map = {}
        for s in content["sales"]:
            count_map[s["snack_id"]] = count_map.get(s["snack_id"], 0) + 1
        best_id = max(count_map, key=count_map.get)
        name = content["snacks"][best_id - 1]["name"]
        print(f"Top Snack: {name} ({count_map[best_id]} purchases)")
    else:
        print("Missing keys.")

def top_spending_grade():
    content = read_data()
    if "sales" in content and "students" in content:
        id_grade = {s["student_id"]: s["grade_level"] for s in content["students"]}
        totals = {}
        for s in content["sales"]:
            g = id_grade.get(s["student_id"])
            totals[g] = totals.get(g, 0) + s["total_price"]
        best = max(totals, key=totals.get)
        print(f"Highest Spending Grade: {best} ({totals[best]})")
    else:
        print("Missing keys.")

def busiest_day():
    content = read_data()
    if "sales" in content:
        freq = {}
        for s in content["sales"]:
            freq[s["day"]] = freq.get(s["day"], 0) + 1
        top = max(freq, key=freq.get)
        print(f"Busiest Day: {top} ({freq[top]})")
    else:
        print("Missing sales key.")

def most_active_student():
    content = read_data()
    if "sales" in content and "students" in content:
        id_name = {s["student_id"]: s["name"] for s in content["students"]}
        freq = {}
        for s in content["sales"]:
            freq[s["student_id"]] = freq.get(s["student_id"], 0) + 1
        top = max(freq, key=freq.get)
        print(f"Most Active Buyer: {id_name[top]} ({freq[top]})")
    else:
        print("Missing keys.")

def average_sale_value():
    content = read_data()
    if "sales" in content:
        values = [s["total_price"] for s in content["sales"]]
        print(f"Average Sale: {sum(values)/len(values)}")
    else:
        print("Missing sales key.")

def price_trend_analysis():
    content = read_data()
    if "sales" in content and "snacks" in content:
        snack_prices = {s["snack_id"]: s["price"] for s in content["snacks"]}
        price_groups = {"low": 0, "mid": 0, "high": 0}

        for sale in content["sales"]:
            price = snack_prices.get(sale["snack_id"], 0)
            if price <= 15:
                price_groups["low"] += 1
            elif price <= 20:
                price_groups["mid"] += 1
            else:
                price_groups["high"] += 1

        print("\n--- Price Preference Trend ---")
        for k, v in price_groups.items():
            print(f"{k.capitalize()} price items sold: {v}")

        dominant = max(price_groups, key=price_groups.get)
        print(f"Trend: Customers prefer {dominant}-priced snacks.")
    else:
        print("Missing keys.")

def run_reports():
    top_snack()
    top_spending_grade()
    busiest_day()
    most_active_student()
    average_sale_value()
    price_trend_analysis()

def main():
    add_section("snacks", [])
    add_section("students", [])
    add_section("sales", [])
    add_snack_item("Piattos", "chips", 20)
    add_snack_item("Nova", "chips", 18)
    add_snack_item("Oreo", "cookies", 15)
    add_snack_item("KitKat", "chocolate", 25)
    add_snack_item("Skyflakes", "crackers", 12)
    add_student_entry("Alice Cruz", 10)
    add_student_entry("Brian Santos", 9)
    add_student_entry("Carla Reyes", 10)
    add_student_entry("David Lim", 11)
    add_student_entry("Ella Tan", 10)
    record_sale(1, 1, 2, 40, "2026-03-14", "Saturday")
    record_sale(3, 3, 1, 15, "2026-03-14", "Saturday")
    record_sale(2, 2, 3, 54, "2025-03-15", "Sunday")
    record_sale(5, 4, 1, 25, "2026-03-15", "Sunday")
    record_sale(1, 1, 1, 20, "2026-03-16", "Monday")
    record_sale(4, 5, 2, 24, "2026-03-16", "Monday")

    show_chip_snacks()
    show_sales_by_grade10()
    total_items_today()

    run_reports()

    change_snack_price(1, 22)
    change_student_grade(2, 10)
    change_sale_qty(3, 5)

    delete_snack(5)
    delete_student(3)
    delete_sale(2)

    display_all()

main()