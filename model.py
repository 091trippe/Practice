"""Модель даних Student зі сповіщенням про зміну властивостей
(аналог INotifyPropertyChanged у WPF). Модель не знає про GUI."""

from typing import Callable


class ObservableModel:
    """Базовий клас: повідомляє підписників про зміну властивості."""

    def __init__(self):
        self._listeners: list[Callable[[str, object], None]] = []

    def subscribe(self, listener: Callable[[str, object], None]) -> None:
        """listener(property_name, new_value) викликається після кожної зміни."""
        self._listeners.append(listener)

    def _set(self, name: str, value) -> None:
        if getattr(self, "_" + name, None) == value:
            return  # значення не змінилось — сповіщення не потрібне
        setattr(self, "_" + name, value)
        for listener in self._listeners:
            listener(name, value)


class Student(ObservableModel):

    def __init__(self, name: str, age: int, grade: int):
        super().__init__()
        self.name = name
        self.age = age
        self.grade = grade

    @property
    def name(self) -> str:
        return self._name

    @name.setter
    def name(self, value: str) -> None:
        value = str(value)
        if not value.strip():
            raise ValueError("Ім'я не може бути порожнім")
        self._set("name", value)

    @property
    def age(self) -> int:
        return self._age

    @age.setter
    def age(self, value) -> None:
        try:
            value = int(value)
        except (TypeError, ValueError):
            raise ValueError("Вік має бути цілим числом") from None
        if not 15 <= value <= 100:
            raise ValueError("Вік має бути від 15 до 100")
        self._set("age", value)

    @property
    def grade(self) -> int:
        return self._grade

    @grade.setter
    def grade(self, value) -> None:
        try:
            value = int(value)
        except (TypeError, ValueError):
            raise ValueError("Оцінка має бути цілим числом") from None
        if not 1 <= value <= 12:
            raise ValueError("Оцінка має бути від 1 до 12")
        self._set("grade", value)
