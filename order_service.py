"""Бізнес-логіка: розрахунок замовлення і перевірка даних. Нічого не знає про GUI."""

import math
from dataclasses import dataclass


class OrderValidationError(ValueError):
    """Некоректні вхідні дані замовлення."""


@dataclass
class OrderResult:
    amount: float     # сума покупки
    discount: float   # знижка, %
    savings: float    # сума знижки, грн
    total: float      # до сплати, грн


class OrderService:

    def calculate(self, amount: float, discount: float) -> OrderResult:
        """Рахує суму до сплати. Некоректні дані — OrderValidationError."""
        if amount < 0:
            raise OrderValidationError("Сума не може бути від'ємною.")
        if not 0 <= discount <= 100:
            raise OrderValidationError("Знижка має бути від 0% до 100%.")
        savings = round(amount * discount / 100, 2)
        total = round(amount - savings, 2)
        return OrderResult(amount, discount, savings, total)

    def calculate_from_text(self, amount_text: str, discount_text: str) -> OrderResult:
        """Приймає текст із полів введення, перетворює його на числа і рахує."""
        amount = self._parse_number(amount_text, "Сума")
        discount = self._parse_number(discount_text, "Знижка")
        return self.calculate(amount, discount)

    @staticmethod
    def _parse_number(text: str, field: str) -> float:
        text = text.strip().replace(",", ".")
        if not text:
            raise OrderValidationError(f"Поле «{field}» не заповнене.")
        try:
            value = float(text)
        except ValueError:
            value = math.nan
        if not math.isfinite(value):  # відкидаємо також «nan» та «inf»
            raise OrderValidationError(f"Поле «{field}» має містити число.")
        return value
