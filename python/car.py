from tkinter import *
from PIL import Image, ImageTk

# Create main window
root = Tk()
root.title("Car Viewer")
root.geometry("500x400")
root.config(bg="white")

# List of cars (image, name, price)
cars = [
    {"image": "car1.jpg", "name": "Toyota Camry", "price": "$25,000"},
    {"image": "car2.avif", "name": "Honda Civic", "price": "$22,000"},
    {"image": "car3.avif", "name": "BMW X5", "price": "$55,000"},
    {"image": "car4.jpg", "name": "Mercedes C-Class", "price": "$48,000"},
]

index = 0  # Current car index

# Load image function
def load_image(path):
    img = Image.open(path)
    img = img.resize((300, 200))
    return ImageTk.PhotoImage(img)

# Update displayed car
def update_car():
    global car_img
    car = cars[index]
    car_img = load_image(car["image"])
    image_label.config(image=car_img)
    name_label.config(text=car["name"])
    price_label.config(text=car["price"])

# Next button
def next_car():
    global index
    index = (index + 1) % len(cars)
    update_car()

# Previous button
def prev_car():
    global index
    index = (index - 1) % len(cars)
    update_car()

# Widgets
image_label = Label(root, bg="white")
image_label.pack(pady=10)

name_label = Label(root, text="", font=("Arial", 16, "bold"), bg="white")
name_label.pack()

price_label = Label(root, text="", font=("Arial", 14), fg="green", bg="white")
price_label.pack()

frame = Frame(root, bg="white")
frame.pack(pady=20)

prev_btn = Button(frame, text="Previous", command=prev_car, width=10, bg="#ddd")
prev_btn.grid(row=0, column=0, padx=10)

next_btn = Button(frame, text="Next", command=next_car, width=10, bg="#ddd")
next_btn.grid(row=0, column=1, padx=10)

# Display first car
update_car()

root.mainloop()
