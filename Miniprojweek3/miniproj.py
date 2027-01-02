class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def total(self):
        return self.price * self.quantity


class Bill:
    def __init__(self):
        self.items = []

    def add_product(self, product):
        self.items.append(product)

    def subtotal(self):
        total = 0
        for item in self.items:
            total = total + item.total()
        return total

    def display(self):
        print()
        print("Item", "Price", "Qty", "Total", sep="\t")
        print("----------------------------------")
        for item in self.items:
            print(item.name, item.price, item.quantity, item.total(), sep="\t")
        print("----------------------------------")

        sub = self.subtotal()
        tax = round(sub * 18 / 100, 2)
        final = sub + tax

        print("Subtotal:", sub)
        print("Tax (18%):", tax)
        print("Final Bill:", final)


bill = Bill()
n = int(input("How many products? "))

for i in range(n):
    name = input("Enter product name: ")
    price = float(input("Enter price: "))
    quantity = int(input("Enter quantity: "))
    product = Product(name, price, quantity)
    bill.add_product(product)

bill.display()