# A simple shop till
class CashRegister:
    def __init__(self, discount=0):
        self._discount = 0
        self.discount = discount
        self.total = 0
        self.items = []
        self.previous_transactions = []

    @property
    def discount(self):
        return self._discount

    @discount.setter
    def discount(self, value):
        if isinstance(value, int) and 0 <= value <= 100:
            self._discount = value
        else:
            print("Not valid discount")

    # Adds items and records the sale
    def add_item(self, item, price, quantity=1):
        self.total = round(self.total + price * quantity, 2)
        self.items.extend([item] * quantity)
        self.previous_transactions.append(
            {"item": item, "price": price, "quantity": quantity}
        )

    # Takes the percentage off the total
    def apply_discount(self):
        if self.discount == 0 or not self.previous_transactions:
            print("There is no discount to apply.")
            return
        self.total = round(self.total * (100 - self.discount) / 100, 2)
        if self.total == int(self.total):
            self.total = int(self.total)
        print(f"After the discount, the total comes to ${self.total}.")

    #Unoes the most recent sale
    def void_last_transaction(self):
        if not self.previous_transactions:
            print("There is no transaction to void.")
            return
        last = self.previous_transactions.pop()
        amount = last["price"] * last["quantity"]
        self.total = round(self.total - amount, 2)
        del self.items[-last["quantity"]:]