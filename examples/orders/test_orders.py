import unittest

from orders import serialize


class OrdersTest(unittest.TestCase):
    def test_paid(self):
        self.assertEqual(serialize("paid"), {"status": "paid"})
