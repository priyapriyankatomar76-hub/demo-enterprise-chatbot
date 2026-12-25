bookings = [
    {"id": 1, "customer": "Priya", "guests": 4},
    {"id": 2, "customer": "Rahul", "guests": 2},
    {"id": 3, "customer": "Amit", "guests": 6}
]

for booking in bookings:
    print(booking["guests"])


booking = {
    "customer_name": "Priya",
    "restaurant": "Food Hub",
    "date": "2027-01-15",
    "time": "19:00",
    "guests": 4
}

def create_booking(booking):
    # Placeholder for booking creation logic
    # In a real application, you would save the booking to a database or perform other actions
    if booking["guests"] <= 0:
        return {
            "message": "Invalid number of guests. Booking not created."
        }
    response = {
        "status": "success",
        "message": "Booking created successfully",
        "customer_name": booking["customer_name"],
        "restaurant": booking["restaurant"],
        "date": booking["date"],
        "time": booking["time"],
        "guests": booking["guests"]
    }
    return response
result = create_booking(booking)
print(result)


order = {
    "customer": "Priya",
    "item": "Pizza",
    "quantity": 2,
    "price": 250
}
def calulate_total(order):
    try:
       total = order["quantity"] * order["price"]
    except KeyError as e:
        return e
    return total


response = {
    "status": "success",
    "message": "Order placed successfully",
    "customer": order["customer"],
    "item": order["item"],
    "quantity": order["quantity"],
    "price": calulate_total(order)
}
print(response)

amounts = [200, 500, 800, 1000, 1500]

results = []

for amount in amounts:
    if amount > 200:
        results.append(amount)

print(results)

 #list comprehension
results = [amount for amount in amounts if amount >200]
print(results)

# Imagine your RAG application retrieves 10 documents, but you want only documents with a relevance score greater than 0.7.
documents = [
    {"text": "Document A", "score": 0.9},
    {"text": "Document B", "score": 0.4},
    {"text": "Document C", "score": 0.85}
]
relevant_docs = [doc for doc in documents if doc["score"] > 0.7]

print(relevant_docs)

# dynamically create dictionaries using dictionary comprehension
keys = ["priya", "rahul", "amit"]

dic= {k: len(k) for k in keys}

print(dic)


