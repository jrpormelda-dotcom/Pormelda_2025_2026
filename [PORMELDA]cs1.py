products = []
prices = []

def add_product():
    name = input("Product name: ")
    price = float(input("Price: "))
    products.append(name)
    prices.append(price)
    print("Added!")

def display_products():
    if not products:
        print("Empty!")
        return
    for i, p in enumerate(products):
        print(f"{i+1}. {p} - ${prices[i]}")

def update_price():
    name = input("Item to update: ")
    if name not in products:
        print("Not found!")
        return
    new_price = float(input("New price: "))
    index = products.index(name)
    prices[index] = new_price
    print("Updated.")

def search_product():
    name = input("Item to search: ")
    if name not in products:
        print("Not found!")
        return
    index = products.index(name)
    print(f"{name} - ${prices[index]}")

while True:
    print("\n1. Add")
    print("2. Show")
    print("3. Update")
    print("4. Search")
    print("5. Exit")

    choice = input("Choose: ")

    if choice == '1':
        add_product()
    elif choice == '2':
        display_products()
    elif choice == '3':
        update_price()
    elif choice == '4':
        search_product()
    elif choice == '5':
        break
    else:
        print("Invalid.")
