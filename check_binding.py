"""Перевірка Data Binding без вікна: замість tk.StringVar — проста змінна
з тими самими методами get/set/trace_add. Запуск: python check_binding.py"""

from binding import Binding
from model import Student


class FakeVar:
    """Імітація tk.StringVar: зберігає текст і викликає trace-обробники."""

    def __init__(self):
        self._value = ""
        self._callbacks = []

    def get(self):
        return self._value

    def set(self, value):
        self._value = value
        for callback in self._callbacks:
            callback()

    def trace_add(self, _mode, callback):
        self._callbacks.append(callback)


def main() -> None:
    student = Student("Олена Коваль", 19, 10)
    errors = {}
    fields = {p: FakeVar() for p in ("name", "age", "grade")}
    labels = {p: FakeVar() for p in ("name", "age", "grade")}
    for prop in fields:
        Binding(student, prop, fields[prop], "TwoWay",
                lambda p, m: errors.__setitem__(p, m))
        Binding(student, prop, labels[prop], "OneWay")

    def show(title):
        print(title)
        print("  Поля:  ", {p: v.get() for p, v in fields.items()})
        print("  Мітки: ", {p: v.get() for p, v in labels.items()})
        print("  Модель:", student.name, student.age, student.grade)

    show("1) Початковий стан (значення прийшли з моделі через прив'язку):")

    fields["grade"].set("12")          # користувач ввів у поле
    show("2) Користувач ввів оцінку 12 у поле:")

    student.age += 1                   # змінили модель у коді
    show("3) Модель змінено в коді (вік +1) — поле й мітка оновились самі:")

    fields["age"].set("abc")           # некоректне значення
    show("4) Некоректне введення «abc» у поле віку:")
    print("  Помилка:", errors["age"])

    fields["grade"].set("15")
    print("5) Некоректне введення «15» в оцінку:")
    print("  Помилка:", errors["grade"], "| оцінка в моделі:", student.grade)

    fields["name"].set("   ")
    print("6) Порожнє ім'я:")
    print("  Помилка:", errors["name"], "| ім'я в моделі:", student.name)

    typed = ""
    for ch in "Ірина Шевчук":           # набір імені по одній літері
        typed += ch
        fields["name"].set(typed)
    print("7) Ім'я набрано по літерах:", repr(fields["name"].get()), "→ модель:", repr(student.name))

    assert student.name == "Ірина Шевчук"
    student.name = "Олена Коваль"
    assert student.age == 20 and student.grade == 12 and student.name == "Олена Коваль"
    print("\nУсі перевірки пройдено.")


if __name__ == "__main__":
    main()
