"""Smart Home Device Manager: add, switch, dim and list devices."""
import json
import os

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


def main():
    try:
        home = Home()
        while True:
            print("\n1.Add  2.Switch on/off  3.Brightness  4.List  5.Exit")
            choice = input("Choose: ").strip()
            try:
                if choice == "1":
                    name = input("Device name: ")
                    kind = input("Is it a light? (y/n): ").strip().lower()
                    if kind not in ("y", "n"):
                        raise ValueError("Please enter y or n.")
                    home.add_device(name, kind == "y")
                    print("Device added.")
                elif choice == "2":
                    name = input("Device name: ")
                    state = input("on or off: ").strip().lower()
                    if state not in ("on", "off"):
                        raise ValueError("Please enter on or off.")
                    home.switch(name, state == "on")
                    print("Done.")
                elif choice == "3":
                    name = input("Light name: ")
                    text = input("Brightness (0-100): ").strip()
                    if not text.isdecimal():
                        raise ValueError("Enter a whole number from 0 to 100.")
                    home.set_brightness(name, int(text))
                    print("Brightness changed.")
                elif choice == "4":
                    print("\n".join(home.list_devices()) or "No devices yet.")
                elif choice == "5":
                    break
                else:
                    print("Invalid choice. Enter 1-5.")
            except ValueError as error:
                print("Error:", error)
            except OSError:
                print("Error: could not save the file.")
    except (KeyboardInterrupt, EOFError):
        print("\nGoodbye.")
    except OSError:
        print("Error: could not open the data file.")


if __name__ == "__main__":
    main()
