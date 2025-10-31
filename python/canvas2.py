from tkinter import *



root = Tk()
root.title("Canvas")
root.geometry("500x400")

canvas = Canvas(width=500, height=400, bg='white')
canvas.pack()

circle = canvas.create_oval(50, 50, 100, 100, fill="red")

step = 10

def move_circle(event):
    key = event.keysym
    if key == "Up":
        canvas.move(circle, 0, -step)
    elif key == "Down":
        canvas.move(circle, 0, step)
    elif key == "Left":
        canvas.move(circle, -step, 0)
    elif key == "Right":
        canvas.move(circle, step, 0)

root.bind("<Up>", move_circle)
root.bind("<Down>", move_circle)
root.bind("<Left>", move_circle)
root.bind("<Right>", move_circle)

root.mainloop()

