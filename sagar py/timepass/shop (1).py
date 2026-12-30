"""Simple shop: Page 1 details, Page 2 products, Page 3 bill."""
import json
import os
import tkinter as tk
from tkinter import messagebox, filedialog, ttk


class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def delivery(self):
        return 50


class DigitalProduct(Product):      # inheritance: no delivery charge
    def delivery(self):
        return 0


# product id : product
CATALOG = {1: Product("Notebook", 60), 2: Product("Headphones", 800),
           3: Product("Bottle", 250), 4: DigitalProduct("E-book", 199)}


class Cart:
    def __init__(self):
        self.items = {}             # product id : quantity

    def add(self, pid, qty):
        qty = int(qty)              # wrong text raises ValueError
        if pid not in CATALOG or qty <= 0:
            raise ValueError("Wrong product or quantity")
        self.items[pid] = self.items.get(pid, 0) + qty

    def remove(self, pid):
        if pid not in self.items:
            raise ValueError("Not in cart")
        del self.items[pid]

    def total(self):
        return sum(CATALOG[i].price * q + CATALOG[i].delivery()
                   for i, q in self.items.items())

    def bill(self, name, phone):
        text = f"Name: {name}\nPhone: {phone}\n\n"
        for i, q in self.items.items():
            p = CATALOG[i]
            text += f"{p.name} x {q} = ₹{p.price * q} (delivery ₹{p.delivery()})\n"
        return text + f"\nTOTAL: ₹{self.total()}\n\n🙏 Thank you, {name}!"


def valid_customer(name, phone):
    return (name.replace(" ", "").isalpha()
            and len(phone) == 10 and phone.isascii() and phone.isdigit())


def save_data(path, name, phone, cart):
    with open(path, "w", encoding="utf-8") as f:
        json.dump({"name": name, "phone": phone,
                   "items": list(cart.items.items())}, f)


def load_data(path):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    cart = Cart()
    for pid, qty in data["items"]:
        cart.add(pid, qty)
    return str(data["name"]), str(data["phone"]), cart


def load_image(filename):
    """Load a picture kept beside this file; use a blank one if it is missing."""
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), filename)
    try:
        return tk.PhotoImage(file=path)
    except tk.TclError:
        return tk.PhotoImage(width=40, height=40)


# ---------- Colours ----------
BG, DARK, PINK = "#fff4e6", "#3d2c5e", "#e0457b"
TICKET = "#fffbea"


def apply_colours(root):
    """Set the look of all widgets (call before creating them)."""
    root.configure(bg=BG)
    for option, value in (("*Frame.background", BG), ("*Label.background", BG),
                          ("*Label.foreground", DARK), ("*Label.font", "Arial 12 bold"),
                          ("*Button.background", PINK), ("*Button.foreground", "white"),
                          ("*Button.activeBackground", DARK),
                          ("*Button.activeForeground", "white"),
                          ("*Button.font", "Arial 11 bold"), ("*Button.padX", 12),
                          ("*Listbox.background", "#e8f7f4"),
                          ("*Listbox.selectBackground", "#27a58c")):
        root.option_add(option, value)


# ---------- Page 1 ----------
class CustomerPage(tk.Frame):
    def __init__(self, app):
        super().__init__(app.root)
        self.app = app
        tk.Label(self, text="Name").grid(row=0, column=0, padx=5, pady=5)
        tk.Label(self, text="Phone").grid(row=1, column=0, padx=5, pady=5)
        self.name = tk.Entry(self)
        self.phone = tk.Entry(self)
        self.name.grid(row=0, column=1)
        self.phone.grid(row=1, column=1)
        tk.Button(self, text="Next ➡", command=self.next).grid(row=2, column=1, pady=15)

    def next(self):
        if valid_customer(self.name.get().strip(), self.phone.get().strip()):
            self.app.show(self.app.page2)
        else:
            messagebox.showwarning("Oops", "Enter a name and 10-digit phone")


# ---------- Page 2 ----------
class ProductPage(tk.Frame):
    def __init__(self, app):
        super().__init__(app.root)
        self.app = app
        tk.Label(self, text="Select a product").pack()
        ttk.Style().configure("Treeview", rowheight=44)
        self.products = ttk.Treeview(self, show="tree", height=4, selectmode="browse")
        self.products.column("#0", width=260)
        files = ["notebook.png", "headphones.png", "bottle.png", "ebook.png"]
        self.images = [load_image(f) for f in files]    # keep a reference
        for (pid, p), image in zip(CATALOG.items(), self.images):
            self.products.insert("", tk.END, iid=str(pid), image=image,
                                 text=f"  {p.name} - ₹{p.price}")
        self.products.pack()
        tk.Label(self, text="Quantity").pack()
        self.qty = tk.Entry(self)
        self.qty.pack()
        tk.Button(self, text="🛒 Add", command=self.add).pack(pady=4)
        tk.Label(self, text="Your cart").pack()
        self.cart_list = tk.Listbox(self, height=4, width=35, exportselection=False)
        self.cart_list.pack()
        tk.Button(self, text="❌ Remove", command=self.remove).pack(pady=4)
        tk.Button(self, text="🎟 Show ticket", command=self.bill).pack(pady=4)

    def refresh(self):
        self.cart_list.delete(0, tk.END)
        for i, q in self.app.cart.items.items():
            self.cart_list.insert(tk.END, f"{CATALOG[i].name} x {q}")

    def add(self):
        try:
            pid = int(self.products.selection()[0])
            self.app.cart.add(pid, self.qty.get())
            self.refresh()
        except (IndexError, ValueError):
            messagebox.showerror("Oops", "Select a product and enter a quantity")

    def remove(self):
        try:
            pid = list(self.app.cart.items)[self.cart_list.curselection()[0]]
            self.app.cart.remove(pid)
            self.refresh()
        except IndexError:
            messagebox.showerror("Oops", "Select a cart item")

    def bill(self):
        if self.app.cart.items:
            self.app.show(self.app.page3)
        else:
            messagebox.showinfo("Cart", "Your cart is empty")


# ---------- Page 3 ----------
class BillPage(tk.Frame):
    def __init__(self, app):
        super().__init__(app.root)
        self.app = app
        self.text = tk.Label(self, justify="left", bg=TICKET, font=("Courier", 11),
                             relief="ridge", bd=6, padx=15, pady=15)
        self.text.pack(pady=15)
        tk.Button(self, text="🗔 Open in new window", command=self.popup).pack(pady=4)
        tk.Button(self, text="💾 Save", command=app.save).pack(pady=4)
        tk.Button(self, text="⬅ Back", command=lambda: app.show(app.page2)).pack(pady=4)

    def refresh(self):
        page1 = self.app.page1
        bill = self.app.cart.bill(page1.name.get(), page1.phone.get())
        line = "✂ " + "- " * 14
        self.text.config(text=f"{line}\n   🎟 SHOP TICKET 🎟\n\n{bill}\n{line}")

    def popup(self):
        win = tk.Toplevel(self, bg=PINK)
        tk.Label(win, text=self.text["text"], justify="left", bg=TICKET,
                 font=("Courier", 11), padx=20, pady=20).pack(padx=12, pady=12)


# ---------- Main window ----------
class ShopApp:
    def __init__(self, root):
        self.root = root
        self.cart = Cart()
        apply_colours(root)
        self.banner = tk.Label(root, text="👤 Welcome to My Shop", bg=DARK,
                               fg="white", font=("Arial", 16, "bold"), pady=12)
        self.banner.pack(fill="x")
        self.page1 = CustomerPage(self)
        self.page2 = ProductPage(self)
        self.page3 = BillPage(self)
        self.current = self.page1
        self.page1.pack(pady=20)

        menu = tk.Menu(root)
        file_menu = tk.Menu(menu, tearoff=0)
        file_menu.add_command(label="Open", command=self.open)
        file_menu.add_command(label="Save", command=self.save)
        menu.add_cascade(label="File", menu=file_menu)
        root.config(menu=menu)

    def show(self, page):
        self.current.pack_forget()
        if page is not self.page1:
            page.refresh()
        page.pack(pady=20)
        self.current = page
        if page is self.page1:
            self.banner.config(text="👤 Welcome to My Shop", bg=DARK)
        elif page is self.page2:
            self.banner.config(text="🛍 Choose your products", bg="#27a58c")
        else:
            self.banner.config(text="🎉 Your ticket", bg=PINK)

    def save(self):
        path = filedialog.asksaveasfilename(defaultextension=".json")
        if path:
            try:
                save_data(path, self.page1.name.get(), self.page1.phone.get(), self.cart)
            except OSError:
                messagebox.showerror("Oops", "Could not save")

    def open(self):
        path = filedialog.askopenfilename()
        if not path:
            return
        try:
            name, phone, self.cart = load_data(path)
        except (OSError, ValueError, KeyError, TypeError):
            messagebox.showerror("Oops", "Wrong file")
            return
        for entry, value in ((self.page1.name, name), (self.page1.phone, phone)):
            entry.delete(0, tk.END)
            entry.insert(0, value)
        self.show(self.page1)       # press Next to continue


if __name__ == "__main__":
    root = tk.Tk()
    root.title("My Shop")
    root.geometry("440x720")
    ShopApp(root)
    root.mainloop()
