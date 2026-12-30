import os
import unittest
from shop import Cart, DigitalProduct, Product, products

TEST_FILE = 'test_cart.json'


class TestShop(unittest.TestCase):
    def setUp(self):
        # har test khali cart se shuru hoga
        if os.path.exists(TEST_FILE):
            os.remove(TEST_FILE)
        self.cart = Cart(TEST_FILE)

    tearDown = lambda self: os.path.exists(TEST_FILE) and os.remove(TEST_FILE)

    def test_1_add_and_total(self):
        self.assertTrue(self.cart.add(1, 2))
        self.assertEqual(self.cart.total(), 1450)

    def test_2_wrong_input(self):
        self.assertFalse(self.cart.add(99, 1))
        self.assertFalse(self.cart.add(1, -5))

    def test_3_remove(self):
        self.cart.add(2, 1)
        self.assertTrue(self.cart.remove(2))
        self.assertFalse(self.cart.remove(2))

    def test_4_inheritance(self):
        self.assertIsInstance(products[3], Product)
        self.assertIsInstance(products[3], DigitalProduct)
        self.assertEqual(products[3].delivery_charge(), 0)

    def test_5_data_saved(self):
        self.cart.add(3, 2)
        self.assertEqual(Cart(TEST_FILE).items, {3: 2})


if __name__ == "__main__":
    unittest.main()
