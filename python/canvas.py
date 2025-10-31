from tkinter import *



root = Tk()
root.title("Canvas")
root.geometry("500x400")

canvas = Canvas(width=500, height=400, bg='white')
canvas.pack()

circle = canvas.create_oval(50, 50, 100, 100, fill="red")

def move():
    canvas.move(circle, 10, 0)
    root.after(25, move)

move()
root.mainloop()
