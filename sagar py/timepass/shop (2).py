"""Simple shop: Page 1 details, Page 2 products, Page 3 bill."""
import json
import os
import tkinter as tk
from tkinter import messagebox, filedialog, ttk

BG, DARK, PINK, GREEN, TICKET = "#fff4e6", "#3d2c5e", "#e0457b", "#27a58c", "#fffbea"


class Product:
    delivery = 50

    def __init__(self, name, price, image):
        self.name, self.price, self.image = name, price, image


class DigitalProduct(Product):      # inheritance: no delivery charge
    delivery = 0


CATALOG = {1: Product("Notebook", 60, "notebook.png"),
           2: Product("Headphones", 800, "headphones.png"),
           3: Product("Bottle", 250, "bottle.png"),
           4: DigitalProduct("E-book", 199, "ebook.png")}


def load_image(filename):
    """Picture kept beside this file; blank if it is missing."""
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), filename)
    try:
        return tk.PhotoImage(file=path)
    except tk.TclError:
        return tk.PhotoImage(width=40, height=40)


def button(parent, text, command):
    tk.Button(parent, text=text, command=command, bg=PINK, fg="white",
              font=("Arial", 11, "bold")).pack(pady=4)


def label(parent, text):
    tk.Label(parent, text=text, bg=BG, fg=DARK, font=("Arial", 12, "bold")).pack()


class ShopApp:
    def __init__(self, root):
        self.cart = {}              # product id : quantity
        root.configure(bg=BG)
        self.banner = tk.Label(root, fg="white", font=("Arial", 16, "bold"), pady=12)
        self.banner.pack(fill="x")
        self.page1, self.page2, self.page3 = (tk.Frame(root, bg=BG) for _ in range(3))

        # Page 1: details
        label(self.page1, "Name")
        self.name = tk.Entry(self.page1)
        self.name.pack()
        label(self.page1, "Phone")
        self.phone = tk.Entry(self.page1)
        self.phone.pack()
        button(self.page1, "Next ➡", self.next)

        # Page 2: products
        label(self.page2, "Select a product")
        ttk.Style().configure("Treeview", rowheight=44)
        self.products = ttk.Treeview(self.page2, show="tree", height=4, selectmode="browse")
        self.images = [load_image(p.image) for p in CATALOG.values()]  # keep reference
        for (pid, p), image in zip(CATALOG.items(), self.images):
            self.products.insert("", "end", iid=str(pid), image=image,
                                 text=f"  {p.name} - ₹{p.price}")
        self.products.pack()
        label(self.page2, "Quantity")
        self.qty = tk.Entry(self.page2)
        self.qty.pack()
        button(self.page2, "🛒 Add", self.add)
        label(self.page2, "Your cart")
        self.cart_list = tk.Listbox(self.page2, height=4, width=35, exportselection=False)
        self.cart_list.pack()
        button(self.page2, "❌ Remove", self.remove)
        button(self.page2, "🎟 Show ticket", self.ticket)

        # Page 3: bill
        self.text = tk.Label(self.page3, justify="left", bg=TICKET, font=("Courier", 11),
                             relief="ridge", bd=6, padx=15, pady=15)
        self.text.pack(pady=15)
        button(self.page3, "🗔 Open in new window", self.popup)
        button(self.page3, "💾 Save", self.save)
        button(self.page3, "⬅ Back", lambda: self.show(self.page2))

        menu = tk.Menu(root)
        file_menu = tk.Menu(menu, tearoff=0)
        file_menu.add_command(label="Open", command=self.open)
        file_menu.add_command(label="Save", command=self.save)
        menu.add_cascade(label="File", menu=file_menu)
        root.config(menu=menu)
        self.show(self.page1)

    def show(self, page):
        for frame in (self.page1, self.page2, self.page3):
            frame.pack_forget()
        title, colour = {self.page1: ("👤 Welcome to My Shop", DARK),
                         self.page2: ("🛍 Choose your products", GREEN),
                         self.page3: ("🎉 Your ticket", PINK)}[page]
        self.banner.config(text=title, bg=colour)
        page.pack(pady=20)

    def next(self):
        name, phone = self.name.get().strip(), self.phone.get().strip()
        if (name.replace(" ", "").isalpha() and len(phone) == 10
                and phone.isascii() and phone.isdigit()):
            self.refresh()
            self.show(self.page2)
        else:
            messagebox.showwarning("Oops", "Enter a name and 10-digit phone")

    def refresh(self):
        self.cart_list.delete(0, "end")
        for pid, qty in self.cart.items():
            self.cart_list.insert("end", f"{CATALOG[pid].name} x {qty}")

    def add(self):
        try:
            pid, qty = int(self.products.selection()[0]), int(self.qty.get())
            if qty <= 0:
                raise ValueError
            self.cart[pid] = self.cart.get(pid, 0) + qty
            self.refresh()
        except (IndexError, ValueError):
            messagebox.showerror("Oops", "Select a product and enter a quantity")

    def remove(self):
        selected = self.cart_list.curselection()
        if not selected:
            messagebox.showerror("Oops", "Select a cart item")
            return
        del self.cart[list(self.cart)[selected[0]]]
        self.refresh()

    def ticket(self):
        if not self.cart:
            messagebox.showinfo("Cart", "Your cart is empty")
            return
        line = "✂ " + "- " * 14
        text = f"{line}\n   🎟 SHOP TICKET 🎟\n\nName: {self.name.get()}\nPhone: {self.phone.get()}\n\n"
        total = 0
        for pid, qty in self.cart.items():
            p = CATALOG[pid]
            text += f"{p.name} x {qty} = ₹{p.price * qty} (delivery ₹{p.delivery})\n"
            total += p.price * qty + p.delivery
        text += f"\nTOTAL: ₹{total}\n\n🙏 Thank you, {self.name.get()}!\n{line}"
        self.text.config(text=text)
        self.show(self.page3)

    def popup(self):
        window = tk.Toplevel(bg=PINK)
        tk.Label(window, text=self.text["text"], justify="left", bg=TICKET,
                 font=("Courier", 11), padx=20, pady=20).pack(padx=12, pady=12)

    def save(self):
        path = filedialog.asksaveasfilename(defaultextension=".json")
        if path:
            try:
                with open(path, "w", encoding="utf-8") as file:
                    json.dump({"name": self.name.get(), "phone": self.phone.get(),
                               "items": list(self.cart.items())}, file)
            except OSError:
                messagebox.showerror("Oops", "Could not save")

    def open(self):
        path = filedialog.askopenfilename()
        if not path:
            return
        try:
            with open(path, encoding="utf-8") as file:
                data = json.load(file)
            cart = {}
            for pid, qty in data["items"]:
                if pid not in CATALOG or int(qty) <= 0:
                    raise ValueError
                cart[pid] = cart.get(pid, 0) + int(qty)
            name, phone = str(data["name"]), str(data["phone"])
        except (OSError, ValueError, KeyError, TypeError):
            messagebox.showerror("Oops", "Wrong file")
            return
        self.cart = cart
        for entry, value in ((self.name, name), (self.phone, phone)):
            entry.delete(0, "end")
            entry.insert(0, value)
        self.show(self.page1)       # press Next to continue


if __name__ == "__main__":
    root = tk.Tk()
    root.title("My Shop")
    root.geometry("440x720")
    ShopApp(root)
    root.mainloop()
