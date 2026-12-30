import tkinter as tk
from tkinter import messagebox, simpledialog

pin = 1234
balance = 1000
history = []


def check_pin():
    entered = simpledialog.askinteger("PIN", "Enter your PIN:")
    if entered == pin:
        return True
    messagebox.showerror("Error", "Wrong PIN!")
    return False


def show_balance():
    if check_pin():
        screen.config(text=f"Balance: ₹{balance}")


def deposit():
    global balance
    if check_pin():
        amt = simpledialog.askinteger("Deposit", "Enter amount:")
        if amt and amt > 0:
            balance += amt
            history.append(f"+ ₹{amt}")
            screen.config(text=f"Balance: ₹{balance}")
        else:
            messagebox.showwarning("Invalid", "Enter a positive amount.")


def withdraw():
    global balance
    if check_pin():
        amt = simpledialog.askinteger("Withdraw", "Enter amount:")
        if amt and 0 < amt <= balance:
            balance -= amt
            history.append(f"- ₹{amt}")
            screen.config(text=f"Balance: ₹{balance}")
        else:
            messagebox.showwarning("Invalid", "Not enough balance or bad amount.")


def change_pin():
    global pin
    if check_pin():
        new_pin = simpledialog.askinteger("Change PIN", "Enter new PIN:")
        if new_pin:
            pin = new_pin
            messagebox.showinfo("Done", "PIN changed!")


def mini_statement():
    if check_pin():
        text = "\n".join(reversed(history)) if history else "No transactions yet."
        messagebox.showinfo("Mini Statement", text)


root = tk.Tk()
root.title("Bank of Sagar")
root.geometry("300x360")
root.configure(bg="#222")

tk.Label(root, text="Sagar ka Bank", bg="#222", fg="white", font=("Arial", 16, "bold")).pack(pady=10)

screen = tk.Label(root, text="Balance: ₹1000", bg="#0B1721", fg="lime", font=("Arial", 16), width=20, height=2)
screen.pack(pady=10)

tk.Button(root, text="Show Balance", width=20, command=show_balance).pack(pady=4)
tk.Button(root, text="Deposit", width=20, command=deposit).pack(pady=4)
tk.Button(root, text="Withdraw", width=20, command=withdraw).pack(pady=4)
tk.Button(root, text="Change PIN", width=20, command=change_pin).pack(pady=4)
tk.Button(root, text="Mini Statement", width=20, command=mini_statement).pack(pady=4)
tk.Button(root, text="Exit", width=20, command=root.quit).pack(pady=4)

root.mainloop()