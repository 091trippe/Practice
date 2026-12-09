"""Приклад виклику OrderService без GUI. Запуск: python console_demo.py

Ті самі ситуації, що й у вікні: поле «Сума» і поле «Знижка» як текст."""

from order_service import OrderService, OrderValidationError


def fmt(value: float) -> str:
    return f"{value:g}"

CASES = [
    ("1200", "10"),    # звичайний розрахунок
    ("1200", "0"),     # нульова знижка
    ("1200", "120"),   # знижка більше 100%
    ("-500", "10"),    # від'ємна сума
    ("абв", "10"),     # не число
    ("", "5"),         # порожнє поле
]


def main() -> None:
    service = OrderService()
    for amount, discount in CASES:
        print(f"Сума: «{amount}», знижка: «{discount}» → ", end="")
        try:
            result = service.calculate_from_text(amount, discount)
            print(f"знижка {fmt(result.savings)} грн, до сплати {fmt(result.total)} грн")
        except OrderValidationError as error:
            print(f"Помилка: {error}")


if __name__ == "__main__":
    main()
