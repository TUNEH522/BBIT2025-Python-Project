import json
import uuid
from datetime import datetime

DB_FILE = "orders_db.json"

class Product:
    def __init__(self, product_id, name, price):
        self.product_id = product_id
        self.name = name
        self.price = price

    def get_price(self):
        return self.price


class DiscountedProduct(Product):
    def get_price(self, quantity=1, is_student=False):
        discount = 0

        if is_student:
            discount += 5

        if quantity >= 3:
            discount += 7

        final_price = self.price * (1 - discount / 100)
        return round(final_price, 2)

class PaymentMethod:
    def pay(self, amount):
        pass


class CardPayment(PaymentMethod):
    def pay(self, amount):
        print(f"Card payment of KSh {amount} successful.")
        return True


class MpesaPayment(PaymentMethod):
    def pay(self, amount):
        print(f"M-Pesa payment of KSh {amount} successful.")
        return True


class Order:
    def __init__(self, customer, product, quantity, is_student):
        self.order_id = str(uuid.uuid4())[:8]
        self.customer = customer
        self.product = product
        self.quantity = quantity
        self.is_student = is_student
        self.unit_price = product.get_price(quantity, is_student)
        self.total_price = self.unit_price * quantity
        self.date = datetime.now().strftime("%Y-%m-%d %H:%M")
        self.paid = False

    def to_dict(self):
        return {
            "order_id": self.order_id,
            "customer": self.customer,
            "product": self.product.name,
            "quantity": self.quantity,
            "unit_price": self.unit_price,
            "total_price": self.total_price,
            "date": self.date,
            "paid": self.paid
        }


def load_orders():
    try:
        with open(DB_FILE, "r") as f:
            return json.load(f)
    except:
        return []


def save_orders(data):
    with open(DB_FILE, "w") as f:
        json.dump(data, f, indent=4)


products = {
    "P1": DiscountedProduct("P1", "Laptop", 70000),
    "P2": DiscountedProduct("P2", "Monitor", 12000),
    "P3": DiscountedProduct("P3", "Keyboard", 4500),
    "P4": DiscountedProduct("P4", "Mouse", 1800)
}


def add_order():
    name = input("Customer name: ")

    print("\nProducts:")
    for k, v in products.items():
        print(k, v.name, "KSh", v.price)

    pid = input("Select product ID: ").upper()
    if pid not in products:
        print("Invalid product.")
        return

    qty = int(input("Quantity: "))
    student = input("Is student? (y/n): ").lower() == "y"

    order = Order(name, products[pid], qty, student)

    print("Payment method:")
    print("1. Card")
    print("2. M-Pesa")
    choice = input("Choose: ")

    payment = CardPayment() if choice == "1" else MpesaPayment()
    order.paid = payment.pay(order.total_price)

    data = load_orders()
    data.append(order.to_dict())
    save_orders(data)

    print("Order saved. ID:", order.order_id)


def view_orders():
    data = load_orders()
    if not data:
        print("No orders found.")
        return

    for o in data:
        print(o)


def search_order():
    oid = input("Enter Order ID: ")
    data = load_orders()
    for o in data:
        if o["order_id"] == oid:
            print(o)
            return
    print("Order not found.")


def update_order():
    oid = input("Enter Order ID to update: ")
    data = load_orders()

    for o in data:
        if o["order_id"] == oid:
            o["quantity"] = int(input("New quantity: "))
            o["total_price"] = o["quantity"] * o["unit_price"]
            save_orders(data)
            print("Order updated.")
            return

    print("Order not found.")


def main():
    while True:
        print("\n--- MAGENTA COMPUTERS ---")
        print("1. Add new order")
        print("2. View all orders")
        print("3. Search order")
        print("4. Update order")
        print("5. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            add_order()
        elif choice == "2":
            view_orders()
        elif choice == "3":
            search_order()
        elif choice == "4":
            update_order()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
