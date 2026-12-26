# Day 1: total of a list
def calculate_total(prices):
    total = 0
    for price in prices:
        total += price
    return total

# Day 2: dictionaries and loops
bookings = [
    {"id": 1, "customer": "Priya", "guests": 4},
    {"id": 2, "customer": "Rahul", "guests": 2},
    {"id": 3, "customer": "Amit", "guests": 6}
]

for booking in bookings:
    print(booking["guests"])

# Day 2: order total with error handling
def calculate_order_total(order):
    try:
        return order["quantity"] * order["price"]
    except KeyError as e:
        return f"Missing key in order: {e}"

order = {
    "customer": "Priya",
    "item": "Pizza",
    "quantity": 2,
    "price": 250
}

print(calculate_order_total(order))

# Day 2: list comprehension
amounts = [200, 500, 800, 1000, 1500]
results = [amount for amount in amounts if amount > 200]
print(results)

# Day 2: dictionary comprehension
keys = ["priya", "rahul", "amit"]
name_lengths = {k: len(k) for k in keys}
print(name_lengths)

# Day 1 check
print(calculate_total([100, 250, 75]))

class TaskManager:
    def __init__(self):
        self.tasks = []

    def add(self, title):
        self.tasks.append({"title": title, "done": False})

    def show(self):
        for number, task in enumerate(self.tasks,start=1):
            mark = "✓" if task["done"] else " "
            print(f"{number}. [{mark}] {task['title']}")

    def mark_done(self, number):
        self.tasks[number - 1]["done"] = True



manager = TaskManager()
manager.add("Learn FastAPI")
manager.add("Write tests")
manager.mark_done(1)
manager.show()