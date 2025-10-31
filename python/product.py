products = {
    "laptop": 750,
    "phone": 500,
    "Headset": 50,
    "Keyboard": 30,
    "Mouse": 20,
    "Monitor": 200,
    "Charger": 25
    }

limit = float(input("Enter a dollar amount: "))
print("Products Cheaper than", "$", limit)
found = False
for item,price in products.items():
    if price < limit:
        print(item, ":", price)
        found = True
if not found:
    print("no product found")
