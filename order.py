class Order:
    def __init__(self):
        self.items = []
        self.discount = 0  # percent

    def place(self, cake):
        self.items.append(cake)
        print("Added:", cake.name)

    def total(self):
        total = 0
        for cake in self.items:
            total += cake.price
        return total - total * self.discount / 100

    def apply_discount(self, percent):
        self.discount = percent
        print("Discount applied:", percent, "%")

    def display(self):
        print("\n--- Your Order ---")
        for cake in self.items:
            print(cake.name, "- €" + str(cake.price))
        print("Total: €" + str(round(self.total(), 2)))

    def save_to_txt(self):
        file = open("order.txt", "w")
        for cake in self.items:
            file.write(cake.name + " - €" + str(cake.price) + "\n")
        file.write("Total: €" + str(round(self.total(), 2)) + "\n")
        file.close()
        print("Order saved to order.txt")