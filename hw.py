import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.title("ATM PIN Setup")
root.geometry("420x500")
root.configure(bg="#f2f2f2")

details_frame = tk.Frame(root, relief="raised", borderwidth=3, bg="white")
details_frame.place(x=20, y=20, width=380, height=150)

tk.Label(details_frame, text="Account Number:", bg="white").place(x=20, y=20)
acc_entry = tk.Entry(details_frame)
acc_entry.place(x=150, y=20, width=200)

tk.Label(details_frame, text="Name:", bg="white").place(x=20, y=60)
name_entry = tk.Entry(details_frame)
name_entry.place(x=150, y=60, width=200)

tk.Label(details_frame, text="Set PIN:", bg="white").place(x=20, y=100)
pin_entry = tk.Entry(details_frame, show="*")
pin_entry.place(x=150, y=100, width=200)

keypad_frame = tk.Frame(root, relief="sunken", borderwidth=3, bg="#e6e6e6")
keypad_frame.place(x=20, y=190, width=380, height=220)

buttons = [
    ["1","2","3"],
    ["4","5","6"],
    ["7","8","9"],
    ["Clear","0","Enter"]
]

def press_key(value):
    if value == "Clear":
        pin_entry.delete(0, tk.END)
    elif value == "Enter":
        pass
    else:
        pin_entry.insert(tk.END, value)

for r, row in enumerate(buttons):
    for c, val in enumerate(row):
        btn = tk.Button(keypad_frame, text=val, width=10, height=2,
                        command=lambda v=val: press_key(v))
        btn.grid(row=r, column=c, padx=5, pady=5)


output_box = tk.Text(root, height=5, width=45)
output_box.place(x=20, y=430)

def submit_details():
    acc = acc_entry.get()
    name = name_entry.get()
    pin = pin_entry.get()

    output_box.delete("1.0", tk.END)
    output_box.insert(tk.END, f"Account Number: {acc}\n")
    output_box.insert(tk.END, f"Name: {name}\n")
    output_box.insert(tk.END, f"PIN Set Successfully!\n")

submit_btn = tk.Button(root, text="Save PIN", bg="#4CAF50", fg="white",
                       command=submit_details)
submit_btn.place(x=160, y=390, width=100, height=30)

root.mainloop()
