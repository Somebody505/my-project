from tkinter import *
root = Tk()
root.title("Генератор паролей")
root.geometry("242x267")
root.resizable(False, False)

lowercase = BooleanVar()
uppercase = BooleanVar()
numerals = BooleanVar()
sign = BooleanVar()

frame1 = LabelFrame(root, text="Символы")
frame1.grid(row=0, column=0, padx=10, pady=10, sticky="ew")

lower = Checkbutton(frame1, text="abcdefghijklmnopqrstuvwxyz",
                    variable=lowercase)
lower.grid(row=0, column=0, sticky="w")

upper = Checkbutton(frame1, text="ABCDEFGHIJKLMNOPQRSTUVWXYZ",
                    variable=uppercase)
upper.grid(row=1, column=0, sticky="w")

numbers = Checkbutton(frame1, text="1234567890",
                      variable=numerals)
numbers.grid(row=2, column=0, sticky="w")

signs = Checkbutton(frame1, text="!@#$%^&*()", variable=sign)
signs.grid(row=3, column=0, sticky="w")

password = Listbox(frame1, width=30, height=5)
password.grid(row=4, column=0)

action = Button(frame1, text="Сгенирировать пароль")
action.grid(row=5, column=0, pady=10)

if __name__ == "main":
    root.mainloop
