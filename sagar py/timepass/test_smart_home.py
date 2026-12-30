"""Five test cases. Run: python -m unittest test_smart_home -v"""
import os
import tempfile
import unittest

from smart_home import Home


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
    unittest.main()
