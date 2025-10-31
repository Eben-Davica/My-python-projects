from tkinter import *

def calc():
    try:
        amount = float(entry_amount.get())
        rate = float(entry_rate.get())
        time = float(entry_time.get())
        
        interest = (amount * rate * time) / 100
        output.config(text=f"Simple Interest = ₦{interest:.2f}")
        entry_amount.delete(0, END)
        entry_rate.delete(0, END)
        entry_time.delete(0, END)
    except ValueError:
        output.config(text="Please enter valid numbers!")

root = Tk()
root.title("Simple Interest Calculator")

message_label = Label(text ="Enter an amount", font=("Verdana", 16))
message_label.grid(row=0, column=0, padx=5, pady=5)
entry_amount = Entry(font=('Verdana', 16), width=10)
entry_amount.grid(row=0, column=1, padx=5, pady=5)


message_label2 = Label(text="Enter your rate(%)", font=("Verdana", 16))
message_label2.grid(row=1, column=0, padx=5, pady=5)
entry_rate = Entry(font=('Verdana', 16), width=10)
entry_rate.grid(row=1, column=1, padx=5, pady=5)


message_label3 = Label(text="Enter a time period (Years)", font=("Verdana", 16))
message_label3.grid(row=2, column=0, padx=5, pady=5)
entry_time = Entry(font=('Verdana', 16), width=10)
entry_time.grid(row=2, column=1, padx=5, pady=5)

calc_button = Button(text="Ok", font=("Verdana", 16), command=calc, bg="#4CAF50", fg="white")
calc_button.grid(row=3, column=0, columnspan=2, pady=10)


output = Label(text="Simple Interest = ₦0.00", font=("Verdana", 16, "bold"))
output.grid(row=4, column=0, columnspan=2, pady=10)

mainloop()


