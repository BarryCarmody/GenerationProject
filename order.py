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
        return float(total - total * self.discount / 100)

    def apply_discount(self, percent):
        self.discount = percent
        print("Discount applied:", percent, "%")

    def display(self):
        print("\n--- Your Order ---")
        for cake in self.items:
            print(cake.name, "- €" + str(cake.price))

        if self.discount > 0:
            print(f"Discount {self.discount}%")
        print("Total: €" + str(round(self.total(), 2)))

    def save_to_txt(self):
        file = open("order.txt", "w")
        for cake in self.items:
            file.write(cake.name + " - €" + str(cake.price) + "\n")
        if self.discount > 0:
            file.write(f"Discount {self.discount}%")
        file.write("Total: €" + str(round(self.total(), 2)) + "\n")
        file.close()
        print("Order saved to order.txt")