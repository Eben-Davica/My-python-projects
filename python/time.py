def greet_by_time(hour):
    if 0 <= hour <= 11:
        return "Good morning!"
    elif 12 <= hour <= 16:
        return "Good Afternoon"
    elif 17 <= hour <= 23:
        return "Good Evening"
    else:
        return "Invalid Hour"

num = int(input("Enter the hour: "))
print(greet_by_time (num))
