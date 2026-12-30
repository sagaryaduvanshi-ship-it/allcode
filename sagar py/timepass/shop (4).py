from tkinter import *
from tkinter import messagebox
import sqlite3

FILE_NAME = 'shop.db'


# Normal product (ghar pe delivery hoti hai)
class Product:
    def __init__(self, pid, name, price):
        self.pid = pid
        self.name = name
        self.price = price

    def delivery_charge(self):
        return 50

    def get_info(self):
        return f"{self.pid}. {self.name} - Rs {self.price}"


# Inheritance: DigitalProduct ko Product ki sab cheeze milti hai
class DigitalProduct(Product):
    def delivery_charge(self):
        return 0                      # download hota hai, delivery free

    def get_info(self):
        return super().get_info() + " (Digital)"


products = {
    1: Product(1, "Keyboard", 700),
    2: Product(2, "Mouse", 400),
    3: DigitalProduct(3, "Python Ebook", 300),
    4: DigitalProduct(4, "Music Pack", 150),
}


class Cart:
    def __init__(self, file_name=FILE_NAME):
        self.file_name = file_name
        self.items = {}               # {product_id: quantity}
        self.load()

    def add(self, pid, qty):
        if pid not in products or qty <= 0:
            return False
        self.items[pid] = self.items.get(pid, 0) + qty
        self.save()
        return True

    def remove(self, pid):
        if pid not in self.items:
            return False
        del self.items[pid]
        self.save()
        return True

    def total(self):
        amount = 0
        for pid, qty in self.items.items():
            item = products[pid]
            amount += item.price * qty + item.delivery_charge()
        return amount

    def invoice(self):
        if not self.items:
            return "Cart khali hai."
        text = ""
        for pid, qty in self.items.items():
            item = products[pid]
            text += f"{item.name} x {qty} = Rs {item.price * qty}"
            text += f"  (delivery Rs {item.delivery_charge()})\n"
        return text + f"\nTotal = Rs {self.total()}"

    def save(self):
        conn = sqlite3.connect(self.file_name)
        curr = conn.cursor()
        curr.execute("DELETE FROM cart")
        for pid, qty in self.items.items():
            curr.execute("INSERT INTO cart(pid, qty) VALUES(?, ?)", (pid, qty))
        conn.commit()
        conn.close()

    def load(self):
        conn = sqlite3.connect(self.file_name)
        curr = conn.cursor()
        curr.execute("CREATE TABLE IF NOT EXISTS cart(pid INTEGER PRIMARY KEY, qty INTEGER)")
        curr.execute("SELECT pid, qty FROM cart")
        for pid, qty in curr.fetchall():
            if pid in products:
                self.items[pid] = qty
        conn.commit()
        conn.close()


def main():
    cart = Cart()

    def list_products():
        screen.config(text="\n".join(p.get_info() for p in products.values()))

    def add_item():
        try:
            done = cart.add(int(id_input.get()), int(qty_input.get()))
        except ValueError:
            done = False
        if done:
            messagebox.showinfo(message="Cart me add ho gaya!")
        else:
            messagebox.showinfo(message="Sahi ID aur quantity daalo", icon='error')

    def remove_item():
        try:
            done = cart.remove(int(id_input.get()))
        except ValueError:
            done = False
        if done:
            messagebox.showinfo(message="Item remove ho gaya!")
        else:
            messagebox.showinfo(message="Ye ID cart me nahi hai", icon='error')

    def show_invoice():
        messagebox.showinfo("Invoice", cart.invoice())

    root = Tk()
    root.title("Sagar Shop")
    root.geometry('360x500')
    root.configure(background="#0B1721")

    Label(root, text="Sagar Shop", bg='#0B1721', fg='white', font=('verdana', 18, 'bold')).pack(pady=10)

    screen = Label(root, text="", bg='#16324F', fg='white', font=('verdana', 10),
                   width=36, height=6, justify='left')
    screen.pack(pady=5)

    Label(root, text="Product ID", bg='#0B1721', fg='white', font=('verdana', 11)).pack()
    id_input = Entry(root, width=20)
    id_input.pack()

    Label(root, text="Quantity", bg='#0B1721', fg='white', font=('verdana', 11)).pack()
    qty_input = Entry(root, width=20)
    qty_input.pack()

    for text, command in [("List Products", list_products), ("Add to Cart", add_item),
                          ("Remove", remove_item), ("Show Invoice", show_invoice)]:
        Button(root, text=text, width=18, bg='white', font=('verdana', 10), command=command).pack(pady=5)

    list_products()
    root.mainloop()


if __name__ == "__main__":
    main()
