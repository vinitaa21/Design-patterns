from abc import ABC, abstractmethod

class PaymentStrategy(ABC):
    @abstractmethod
    def pay(self, amount):
        pass

class CreditCard(PaymentStrategy):
    def pay(self, amount):
        print(f"Paid ₹{amount} using Credit Card")

class UPI(PaymentStrategy):
    def pay(self, amount):
        print(f"Paid ₹{amount} using UPI")

class Cash(PaymentStrategy):
    def pay(self, amount):
        print(f"Paid ₹{amount} using Cash")

class ShoppingCart:
    def __init__(self,strategy):
        self.strategy=strategy
    def checkout(self,amount):
        self.strategy.pay(amount)

cart=ShoppingCart(CreditCard())
cart.checkout(5000)
cart=ShoppingCart(UPI())
cart.checkout(500)
cart=ShoppingCart(Cash())
cart.checkout(600)

# Output:
# Paid ₹5000 using Credit Card
# Paid ₹500 using UPI
# Paid ₹600 using Cash