from tkinter import *

# ---------------------- LOGIN FUNCTION ----------------------
def login():
    username = entry_user.get()
    password = entry_pass.get()
    
    if username == "admin" and password == "1234":
        error_label.config(text="")  
        root.destroy()  
        open_calculator()
    else:
        error_label.config(text="Invalid username or password!", fg="red")

# ---------------------- CALCULATOR FUNCTION ----------------------
def open_calculator():
    calc = Tk()
    calc.title("Simple Interest Calculator")

    def calculate():
        try:
            amount = float(entry_amount.get())
            rate = float(entry_rate.get())
            time = float(entry_time.get())
            interest = (amount * rate * time) / 100
            output_label.configure(text='Simple Interest: ₦{:.2f}'.format(interest))
            entry_amount.delete(0, END)
            entry_rate.delete(0, END)
            entry_time.delete(0, END)
        except ValueError:
            output_label.configure(text="Enter valid numbers!", fg="red")

   
    message_label1 = Label(calc, text='Enter Amount', font=('Verdana', 16))
    entry_amount = Entry(calc, font=('Verdana', 16), width=8)
    message_label2 = Label(calc, text='Enter Rate (%)', font=('Verdana', 16))
    entry_rate = Entry(calc, font=('Verdana', 16), width=8)
    message_label3 = Label(calc, text='Enter Time (Years)', font=('Verdana', 16))
    entry_time = Entry(calc, font=('Verdana', 16), width=8)
    calc_button = Button(calc, text='Ok', font=('Verdana', 16), bg='#4CAF50', fg='white', command=calculate)
    output_label = Label(calc, text='', font=('Verdana', 16, 'bold'))

  
    message_label1.grid(row=0, column=0)
    entry_amount.grid(row=0, column=1)
    message_label2.grid(row=1, column=0)
    entry_rate.grid(row=1, column=1)
    message_label3.grid(row=2, column=0)
    entry_time.grid(row=2, column=1)
    calc_button.grid(row=3, column=0, columnspan=2, pady=10)
    output_label.grid(row=4, column=0, columnspan=2)

    calc.mainloop()

# ---------------------- MAIN LOGIN UI ----------------------
root = Tk()
root.title("Login")

login_label = Label(root, text="Login to Access Calculator", font=('Verdana', 16))
user_label = Label(root, text="Username:", font=('Verdana', 16))
pass_label = Label(root, text="Password:", font=('Verdana', 16))

entry_user = Entry(root, font=('Verdana', 16), width=12)
entry_pass = Entry(root, font=('Verdana', 16), width=12, show="*")

login_button = Button(root, text="Login", font=('Verdana', 16), bg='blue', fg='white', command=login)
error_label = Label(root, text="", font=('Verdana', 14))


login_label.grid(row=0, column=0, columnspan=2, pady=10)
user_label.grid(row=1, column=0)
entry_user.grid(row=1, column=1)
pass_label.grid(row=2, column=0)
entry_pass.grid(row=2, column=1)
login_button.grid(row=3, column=0, columnspan=2, pady=10)
error_label.grid(row=4, column=0, columnspan=2)

root.mainloop()
