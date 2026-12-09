"""Тести OrderService без GUI. Запуск: python -m unittest -v"""

import unittest

from order_service import OrderService, OrderValidationError


class TestOrderService(unittest.TestCase):

    def setUp(self):
        self.service = OrderService()

    def test_regular_calculation(self):
        """Звичайний розрахунок: 1200 грн, 10% → 1080 грн."""
        result = self.service.calculate(1200, 10)
        self.assertEqual(result.total, 1080)
        self.assertEqual(result.savings, 120)

    def test_zero_discount(self):
        """Нульова знижка: 1200 грн, 0% → 1200 грн."""
        self.assertEqual(self.service.calculate(1200, 0).total, 1200)

    def test_discount_over_100(self):
        """Некоректні дані: знижка 120% → помилка."""
        with self.assertRaises(OrderValidationError):
            self.service.calculate(1200, 120)

    def test_negative_discount(self):
        """Некоректні дані: знижка -5% → помилка."""
        with self.assertRaises(OrderValidationError):
            self.service.calculate(1200, -5)

    def test_negative_amount(self):
        """Некоректні дані: сума -100 грн → помилка."""
        with self.assertRaises(OrderValidationError):
            self.service.calculate(-100, 10)

    def test_text_input(self):
        """Текст із полів: «1200» і «10» → 1080; «абв» → помилка."""
        self.assertEqual(self.service.calculate_from_text("1200", "10").total, 1080)
        with self.assertRaises(OrderValidationError):
            self.service.calculate_from_text("абв", "10")


if __name__ == "__main__":
    unittest.main(verbosity=2)
