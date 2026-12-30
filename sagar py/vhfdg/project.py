import tkinter as tk
from tkinter import messagebox

NAVY = "#26265c"
PINK_BG = "#fbeaf0"
PINK_BTN = "#d9497a"


class FirstPage:
    def __init__(self, root):
        self.root = root
        root.title("My Shop")
        root.geometry("600x700")
        root.config(bg=PINK_BG)
        self.set_icon()
        self.make_menu()

        tk.Label(root, text="👤  Welcome to My Shop", bg=NAVY, fg="white",font=("Arial", 20, "bold"), pady=20).pack(fill="x")

        form = tk.Frame(root, bg=PINK_BG)
        form.pack(pady=35)
        self.name_entry = self.make_field(form, "Name", 0)
        self.phone_entry = self.make_field(form, "Phone", 1)

        tk.Button(root, text="Next ➡", command=self.next_page,bg=PINK_BTN, fg="white", activebackground=NAVY,activeforeground="white", font=("Arial", 13, "bold"),padx=25, pady=5, cursor="hand2").pack()

        root.bind("<Return>", lambda event: self.next_page())
        self.name_entry.focus()

    def set_icon(self):
        # The icon is optional: the app still runs if the file is missing
        try:
            self.icon = tk.PhotoImage(file="timepass/headphones.png")
            self.root.iconphoto(True, self.icon)
        except tk.TclError:
            pass

    def make_menu(self):
        menubar = tk.Menu(self.root)
        file_menu = tk.Menu(menubar, tearoff=0)
        file_menu.add_command(label="Clear", command=self.clear)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.root.destroy)
        menubar.add_cascade(label="File", menu=file_menu)
        self.root.config(menu=menubar)

    def make_field(self, parent, text, row):
        tk.Label(parent, text=text, bg=PINK_BG, fg=NAVY,
                 font=("Arial", 14, "bold")).grid(row=row, column=0,
                                                  sticky="e", padx=10, pady=10)
        entry = tk.Entry(parent, font=("Arial", 14), width=20, bg="#eef0ff")
        entry.grid(row=row, column=1, pady=10)
        return entry

    def clear(self):
        if self.name_entry.winfo_exists():
            self.name_entry.delete(0, tk.END)
            self.phone_entry.delete(0, tk.END)
            self.name_entry.focus()

    def next_page(self):
        name = self.name_entry.get().strip()
        phone = self.phone_entry.get().strip()

        if not name:
            messagebox.showwarning("Name missing", "Please enter your name.")
            return
        if not (phone.isdigit() and len(phone) == 10):
            messagebox.showwarning("Wrong phone number",
                                   "Please enter a 10-digit phone number.")
            return

        self.root.unbind("<Return>")
        for widget in self.root.winfo_children():
            if not isinstance(widget, tk.Menu):
                widget.destroy()

        tk.Label(self.root, text=f"Hello, {name}!", bg=NAVY, fg="white",font=("Arial", 20, "bold"), pady=20).pack(fill="x")
        tk.Label(self.root, text="Your products will appear here.",bg=PINK_BG, fg=NAVY, font=("Arial", 14)).pack(pady=40)


if __name__ == "__main__":
    root = tk.Tk()
    FirstPage(root)
    root.mainloop()
      

      





z=firstpage()


