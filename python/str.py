cars = [
    ["Toyota Corolla", 5000000],
    ["Honda Civic", 7000000],
    ["Ford Focus", 2000000],
    ["BMW 3 Series", 4000000],
    ["Mercedes C-Class", 8000000],
    ["Audi A4", 9000000],
    ["Hyundai Elantra", 1000000],
    ["Kia Optima", 2300000],
    ["Nissan Altima", 2000000],
    ["Tesla Model 3", 15000000]
]


print("=== Car Management System ===")
username = input("Enter Username: ")
password = input("Enter Password: ")

role = None
if username == "admin" and password == "1234":
    role = "admin"
    print("Admin login successful!")
elif username == "user" and password == "1234":
    role = "user"
    print("User login successful!")
else:
    print("Invalid login! Exiting program...")
    exit()


def search_cars():
    while True:
        try:
            search = int(input("Enter a price to search: "))
        except ValueError:
            print("Invalid input! Please enter a number.")
            continue

        print("Cars with price less than or equal to #" + str(search) + ":")
        counted = 0
        for car in cars:
            if car[1] <= search:
                print(f"- {car[0]}: #{car[1]}")
                counted += 1

        if counted < 1:
            print("No car found within the price range")
        else:
            print(f"\n{counted} Car(s) found in price range")

        again = input("\nDo you want to search again? (yes/no): ").lower()
        if again != "yes":
            break


def add_car():
    car_name = input("\nEnter Car Name: ")
    try:
        car_price = int(input("Enter Car Price: "))
    except ValueError:
        print("Invalid price! Car not added.")
        return

    cars.append([car_name, car_price])
    print(f"{car_name} added successfully with price #{car_price}")



while True:
    if role == "admin":
        print("\n=== Admin Menu ===")
        print("1. View All Cars")
        print("2. Search Cars by Price")
        print("3. Add New Car")
        print("4. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            print("\nList of all Available Cars: ")
            print("--------------------------")
            for car in cars:
                print(f"- {car[0]}: #{car[1]}")
        elif choice == "2":
            search_cars()
        elif choice == "3":
            add_car()
        elif choice == "4":
            print("Exiting program. Goodbye!")
            break
        else:
            print(" Invalid choice, try again!")

    elif role == "user":
        print("=== User Menu ===")
        print("1. Search Cars by Price")
        print("2. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            search_cars()
        elif choice == "2":
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid choice, try again!")
