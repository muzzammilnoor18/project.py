class MenuItem:

    def __init__(self, name, price):
        self.name = name
        self.price = price 

    def describe(self):
        return f"Item: {self.name} cost: €{self.price}"
 

class Food(MenuItem):
    def __init__(self, name, price, description):
        super().__init__(name, price)
        self.description = description

    def describe(self):
        return f"{self.name} - €{self.price} - {self.description}"
    

class Drink(MenuItem):
    def __init__(self, name, price, size):
        super().__init__(name, price)
        self.size = size

    def describe(self):
        return f"{self.name}: €{self.price} {(self.size)}"


class Order():
    def __init__(self):
        self.items = []

    def add_item(self, item):
        self.items.append(item)

    def show_order(self):
        if len(self.items) == 0:
            print("There is nothing")
        else:
            for number, item in enumerate(self.items, 1):
                print(f"{number}. {item.describe()}")            
                
    def total(self):
        result = 0
        for item in self.items:
            result += item.price
        return result


class Restaurant():
    def __init__(self, name):
        self.name = name
        self.menu = {}
        self.order = Order()
        self.setup_menu()

    def setup_menu(self):
        pizza = Food("Pizza", 8, "Cheesy and fresh from the oven")
        self.menu["pizza"] = pizza

        pasta = Food("Pasta", 10, "Saucy and Creamy")
        self.menu["pasta"] = pasta

        burger = Food("Burger", 5.5, "Hot and Crispy")
        self.menu["burger"] = burger

        jamboshawarma = Food("Jambo Shawarma", 7, "Tasty and Juicy")
        self.menu["jamboshawarma"] = jamboshawarma

        hotwings = Food("Hot wings", 7, "Crispy wings")
        self.menu["hotwings"] = hotwings

        fries = Food("Fries", 3.5, "small and crispy")
        self.menu["fries"] = fries

        familydeal = Food("Family deal", 22, "2 crispy burger, 6 x hot wings, fries")
        self.menu["familydeal"] = familydeal

        salad = Food("Salad", 3, "a dish made of mixed ingredients")
        self.menu["salad"] = salad

        colddrink = Drink("Cold drink", 1.99, "Large")
        self.menu["colddrink"] = colddrink

        coffee = Drink("Coffee", 4.5, "Medium")
        self.menu["coffee"] = coffee

        greentea = Drink("Green tea", 4, "Medium" )
        self.menu["greentea"] = greentea

        tea = Drink("Tea", 4.5, "Medium")
        self.menu["tea"] = tea

        water = Drink("Water", 2, "small")
        self.menu["water"] = water

    def show_menu(self):
        if len(self.menu) == 0:
            print("No item in the menu")
        else:
            for number, item in enumerate(self.menu.values(), 1):
                print(f"{number}. {item.describe()}")

    def order_item(self, choice):
        names = choice.replace(",", " and ").split(" and ")
        for name in names:
            name = name.strip().lower()
            if name in self.menu:
                self.order.add_item(self.menu[name])
                print(f"Added {self.menu[name].name} to your order")
            else:
                print("Sorry, We don't have that")           

    def play(self):
        print(f"Welcome to {self.name}")
        while True:
            command  = input("\nEnter the command (help, menu, order, remove, bill, quit):  ").strip().lower()

            if command == "help":
                print("Command: help, menu, order <dish> and <dish>, remove and <dish>, bill, quit")

            elif command == "menu":
                self.show_menu()

            elif command.startswith("order "):
                dish = command[6:]
                self.order_item(dish)

            elif command.startswith("remove "):
                dish = command[7:]
                self.order_item.remove(dish)    

            elif command == "bill":
                self.order.show_order()
                total = self.order.total()
                if total > 20:
                    total *= 0.9
                print(f"You pay: €{total:.2f}")

            elif command == "quit":
                print("GoodBye! Have nice day")
                break
            else:
                print("Unknown command. Type help.")         

system = Restaurant("Byte Bites")
system.play()                