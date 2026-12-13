import unittest
from shop import calc_price, apply_discount, is_valid_email, Cart


class TestShop(unittest.TestCase):
    def test_price(self):
        self.assertEqual(calc_price(50, 3), 150)
        self.assertEqual(calc_price(1.236, 3), 3.71)

    def test_discount(self):
        self.assertEqual(apply_discount(500, 20), 400)
        self.assertEqual(apply_discount(500, 0), 500)
        self.assertEqual(apply_discount(500, 100), 0)

    def test_email(self):
        self.assertTrue(is_valid_email("ivan@example.com"))
        self.assertFalse(is_valid_email("ivan.example.com"))
        self.assertFalse(is_valid_email("ivan@@example.com"))
        self.assertFalse(is_valid_email("iv an@example.com"))
        self.assertFalse(is_valid_email("@example.com"))
        self.assertFalse(is_valid_email("ivan@"))
        self.assertFalse(is_valid_email("ivan@example"))

    def test_add(self):
        cart = Cart()
        self.assertTrue(cart.is_empty())

        cart.add("Хлеб")
        cart.add("Хлеб", 2)
        self.assertEqual(cart.items["Хлеб"], 3)
        self.assertFalse(cart.is_empty())

    def test_total_items(self):
        cart = Cart()
        cart.add("Хлеб", 2)
        cart.add("Молоко", 3)
        self.assertEqual(cart.total_items(), 5)

    def test_remove(self):
        cart = Cart()
        cart.add("Хлеб", 3)
        cart.remove("Хлеб")
        self.assertEqual(cart.total_items(), 2)

        cart.remove("Хлеб", 2)
        self.assertTrue(cart.is_empty())

    def test_price_errors(self):
        with self.assertRaises(ValueError):
            calc_price(-10, 2)
        with self.assertRaises(ValueError):
            calc_price(50, 0)

    def test_discount_errors(self):
        with self.assertRaises(ValueError):
            apply_discount(-100, 10)
        with self.assertRaises(ValueError):
            apply_discount(500, 101)
        with self.assertRaises(ValueError):
            apply_discount(500, -1)

    def test_add_errors(self):
        cart = Cart()
        with self.assertRaises(ValueError):
            cart.add("")
        with self.assertRaises(ValueError):
            cart.add("Хлеб", 0)

    def test_remove_errors(self):
        cart = Cart()
        cart.add("Хлеб", 2)
        with self.assertRaises(KeyError):
            cart.remove("Молоко")
        with self.assertRaises(ValueError):
            cart.remove("Хлеб", 3)
        with self.assertRaises(ValueError):
            cart.remove("Хлеб", 0)
        self.assertEqual(cart.total_items(), 2)


if __name__ == "__main__":
    unittest.main()
