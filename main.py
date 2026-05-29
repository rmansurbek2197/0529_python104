class Restaurant:
    def __init__(self, name):
        self.name = name
        self.menu = []
        self.orders = []

    def add_menu_item(self, item, price):
        self.menu.append((item, price))

    def remove_menu_item(self, item):
        self.menu = [(i, p) for i, p in self.menu if i != item]

    def place_order(self, item, quantity):
        if (item, None) in self.menu:
            self.orders.append((item, quantity))
        else:
            print("Item not found in menu")

    def view_orders(self):
        for i, (item, quantity) in enumerate(self.orders):
            print(f"Order {i+1}: {item} x {quantity}")

    def calculate_total(self):
        total = 0
        for item, quantity in self.orders:
            for i, p in self.menu:
                if i == item:
                    total += p * quantity
        return total

class MenuItem:
    def __init__(self, name, price):
        self.name = name
        self.price = price

class Order:
    def __init__(self, item, quantity):
        self.item = item
        self.quantity = quantity

restaurant = Restaurant("My Restaurant")
restaurant.add_menu_item("Burger", 10)
restaurant.add_menu_item("Fries", 5)
restaurant.add_menu_item("Drink", 3)

while True:
    print("1. Place order")
    print("2. View orders")
    print("3. Calculate total")
    print("4. Exit")
    choice = input("Choose an option: ")
    if choice == "1":
        item = input("Enter item name: ")
        quantity = int(input("Enter quantity: "))
        restaurant.place_order(item, quantity)
    elif choice == "2":
        restaurant.view_orders()
    elif choice == "3":
        print(f"Total: {restaurant.calculate_total()}")
    elif choice == "4":
        break
    else:
        print("Invalid option")