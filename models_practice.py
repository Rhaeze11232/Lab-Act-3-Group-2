class Order:
    def __init__(self, customer, item, quantity, price):
        self.customer = customer
        self.item = item
        self.quantity = quantity
        self.price = price
        
        
    def total(self):
        return self.quantity * self.price

    def can_order(self):
        return 0 < self.quantity <= 10
    
    
    def __str__(self):
        return f"{self.customer} ordered {self.quantity} x {self.item} (₱{self.total():.2f})"

    def to_dict(self):
        return {
            "customer": self.customer,
            "item": self.item,
            "quantity": self.quantity,
            "price": self.price,
            "total": self.total(),
        }
        
        

orders = [
    Order("Ana", "Notebook", 3, 45.0),
    Order("Ben", "Pen", 10, 12.5),
    Order("Carla", "Folder", 2, 20.0),
]

for o in orders:
    print(o)
    print(o.to_dict())
    print(f"{o.customer}: {o.item} x{o.quantity} = ₱{o.total():.2f}")

# Test the rule: one valid, one invalid
valid = Order("Dan", "Ruler", 5, 10.0)
invalid = Order("Eli", "Marker", 15, 30.0)
print("Valid order allowed?", valid.can_order())
print("Invalid order allowed?", invalid.can_order())

# Challenge: Inheritance
class RushOrder(Order):
    RUSH_FEE = 50

    def total(self):
        return super().total() + self.RUSH_FEE


rush = RushOrder("Fe", "Binder", 2, 100.0)
print(rush)
print(f"Regular total: ₱{Order.total(rush):.2f}")
print(f"Rush total: ₱{rush.total():.2f}")