"""Smart Home Device Manager (all in one file).

Run the window:  python smart_home_app.py
Run the tests:   python smart_home_app.py test
"""
import json
import os
import sys
import tempfile
import unittest

try:
    import tkinter as tk
    from tkinter import messagebox, ttk
except ImportError:
    tk = None

DATA_FILE = "devices.json"


class Device:
    """A basic device that can be switched on or off."""

    def __init__(self, name, is_on=False):
        self.name = name
        self.is_on = is_on

    def switch(self, is_on):
        self.is_on = is_on

    def describe(self):
        return f"{self.name} [{type(self).__name__}] - {'ON' if self.is_on else 'OFF'}"

    def to_dict(self):
        return {"type": type(self).__name__, "name": self.name, "is_on": self.is_on}


class Light(Device):
    """A Light is a Device that also has brightness (inheritance)."""

    def __init__(self, name, is_on=False, brightness=100):
        super().__init__(name, is_on)
        self.set_brightness(brightness)

    def set_brightness(self, level):
        if not 0 <= level <= 100:
            raise ValueError("Brightness must be between 0 and 100.")
        self.brightness = level

    def describe(self):
        return f"{super().describe()}, brightness {self.brightness}%"

    def to_dict(self):
        return {**super().to_dict(), "brightness": self.brightness}


class Home:
    """Holds all devices and saves them to a JSON file."""

    def __init__(self, path=DATA_FILE):
        self.path = path
        self.devices = {}  # lowercase name -> device
        self.load()

    def add_device(self, name, is_light=False):
        name = name.strip()
        if not name:
            raise ValueError("Name cannot be empty.")
        if name.lower() in self.devices:
            raise ValueError("A device with this name already exists.")
        self.devices[name.lower()] = Light(name) if is_light else Device(name)
        self.save()

    def find(self, name):
        device = self.devices.get(name.strip().lower())
        if device is None:
            raise ValueError("Device not found.")
        return device

    def switch(self, name, is_on):
        self.find(name).switch(is_on)
        self.save()

    def set_brightness(self, name, level):
        device = self.find(name)
        if not isinstance(device, Light):
            raise ValueError("Only lights have brightness.")
        device.set_brightness(level)
        self.save()

    def list_devices(self):
        return [device.describe() for device in self.devices.values()]

    def save(self):
        with open(self.path, "w", encoding="utf-8") as file:
            json.dump([d.to_dict() for d in self.devices.values()], file, indent=2)

    def load(self):
        if not os.path.exists(self.path):
            return  # first run
        try:
            with open(self.path, encoding="utf-8") as file:
                for item in json.load(file):
                    kind = Light if item.pop("type") == "Light" else Device
                    device = kind(**item)
                    self.devices[device.name.lower()] = device
        except (ValueError, KeyError, TypeError, AttributeError):
            # Keep the damaged file as a backup instead of overwriting it
            self.devices = {}
            os.replace(self.path, self.path + ".bak")
            print("Saved data was damaged. It was moved to a .bak file.")


class SmartHomeApp:
    def __init__(self, root, home):
        self.root = root
        self.home = home
        root.title("Smart Home Device Manager")

        # Add-device row
        top = ttk.Frame(root, padding=10)
        top.pack(fill="x")
        ttk.Label(top, text="Name:").pack(side="left")
        self.name_entry = ttk.Entry(top)
        self.name_entry.pack(side="left", fill="x", expand=True, padx=5)
        self.is_light = tk.BooleanVar()
        ttk.Checkbutton(top, text="Light", variable=self.is_light).pack(side="left")
        ttk.Button(top, text="Add", command=self.add).pack(side="left", padx=5)

        # Device list
        self.table = ttk.Treeview(root, columns=("name", "type", "status", "brightness"),
                                  show="headings", selectmode="browse")
        for column in self.table["columns"]:
            self.table.heading(column, text=column.title())
            self.table.column(column, width=110)
        self.table.pack(fill="both", expand=True, padx=10)
        self.table.bind("<<TreeviewSelect>>", self.show_brightness)

        # Controls
        bottom = ttk.Frame(root, padding=10)
        bottom.pack(fill="x")
        ttk.Button(bottom, text="ON", command=lambda: self.switch(True)).pack(side="left")
        ttk.Button(bottom, text="OFF", command=lambda: self.switch(False)).pack(side="left", padx=5)
        self.level = tk.IntVar(value=100)
        tk.Scale(bottom, from_=0, to=100, orient="horizontal",
                 variable=self.level).pack(side="left", fill="x", expand=True, padx=5)
        ttk.Button(bottom, text="Set brightness", command=self.change_brightness).pack(side="left")

        self.refresh()

    def selected_name(self):
        selected = self.table.selection()
        if not selected:
            raise ValueError("Select a device from the list first.")
        return selected[0]  # row id is the device key

    def run_action(self, action):
        """Run an action, show errors in a popup, then update the list."""
        try:
            action()
        except ValueError as error:
            messagebox.showerror("Error", str(error))
        except OSError:
            messagebox.showerror("Error", "Could not save the file.")
        self.refresh()

    def add(self):
        def action():
            self.home.add_device(self.name_entry.get(), self.is_light.get())
            self.name_entry.delete(0, "end")
        self.run_action(action)

    def switch(self, is_on):
        self.run_action(lambda: self.home.switch(self.selected_name(), is_on))

    def change_brightness(self):
        self.run_action(lambda: self.home.set_brightness(self.selected_name(), self.level.get()))

    def show_brightness(self, _event):
        if self.table.selection():
            device = self.home.find(self.selected_name())
            if isinstance(device, Light):
                self.level.set(device.brightness)

    def refresh(self):
        selected = self.table.selection()
        self.table.delete(*self.table.get_children())
        for key, device in self.home.devices.items():
            brightness = f"{device.brightness}%" if isinstance(device, Light) else "-"
            self.table.insert("", "end", iid=key, values=(
                device.name, type(device).__name__,
                "ON" if device.is_on else "OFF", brightness))
        if selected and self.table.exists(selected[0]):
            self.table.selection_set(selected[0])


def run_gui():
    if tk is None:
        print("Tkinter is not installed.")
        return
    root = tk.Tk()
    try:
        home = Home()
    except OSError:
        messagebox.showerror("Error", "Could not open the data file.")
        root.destroy()
        return
    SmartHomeApp(root, home)
    root.mainloop()


class SmartHomeTests(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()
        self.path = os.path.join(self.folder.name, "test.json")
        self.home = Home(self.path)

    def tearDown(self):
        self.folder.cleanup()

    def test_add_device(self):
        self.home.add_device("Fan")
        self.assertIn("Fan [Device] - OFF", self.home.list_devices())

    def test_switch_on(self):
        self.home.add_device("Fan")
        self.home.switch("fan", True)
        self.assertTrue(self.home.find("Fan").is_on)

    def test_change_brightness(self):
        self.home.add_device("Lamp", is_light=True)
        self.home.set_brightness("Lamp", 40)
        self.assertEqual(self.home.find("Lamp").brightness, 40)

    def test_wrong_input_is_rejected(self):
        self.home.add_device("Lamp", is_light=True)
        with self.assertRaises(ValueError):
            self.home.set_brightness("Lamp", 150)
        with self.assertRaises(ValueError):
            self.home.switch("TV", True)

    def test_data_is_saved(self):
        self.home.add_device("Lamp", is_light=True)
        self.home.set_brightness("Lamp", 25)
        self.assertEqual(Home(self.path).find("Lamp").brightness, 25)


if __name__ == "__main__":
    if sys.argv[1:] == ["test"]:
        unittest.main(argv=sys.argv[:1], verbosity=2)
    else:
        run_gui()