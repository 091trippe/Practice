"""GUI (tkinter) із Data Binding для моделі Student."""

import tkinter as tk
from tkinter import ttk

from binding import Binding
from model import Student

FIELDS = [("name", "Ім'я"), ("age", "Вік"), ("grade", "Оцінка (1–12)")]


class App(tk.Tk):

    def __init__(self, student: Student):
        super().__init__()
        self.student = student
        self.title("Data Binding — Student")
        self.geometry("560x430")
        self.bindings = []
        self.errors: dict[str, str] = {}

        # ---- Редагування: поля введення, прив'язка TwoWay ----
        edit = ttk.LabelFrame(self, text="Редагування (TwoWay)", padding=10)
        edit.pack(fill="x", padx=10, pady=(10, 5))
        for row, (prop, label) in enumerate(FIELDS):
            var = tk.StringVar()
            ttk.Label(edit, text=label + ":").grid(row=row, column=0, sticky="w", pady=2)
            ttk.Entry(edit, textvariable=var, width=30).grid(row=row, column=1, pady=2)
            self.bindings.append(Binding(student, prop, var, "TwoWay", self.show_error))

        # ---- Відображення: мітки, прив'язка OneWay ----
        view = ttk.LabelFrame(self, text="Поточний стан моделі (OneWay)", padding=10)
        view.pack(fill="x", padx=10, pady=5)
        for row, (prop, label) in enumerate(FIELDS):
            var = tk.StringVar()
            ttk.Label(view, text=label + ":").grid(row=row, column=0, sticky="w")
            ttk.Label(view, textvariable=var, font=("Segoe UI", 10, "bold")).grid(
                row=row, column=1, sticky="w", padx=10)
            self.bindings.append(Binding(student, prop, var, "OneWay"))

        # ---- Зміна моделі з коду: інтерфейс оновиться сам ----
        buttons = ttk.Frame(self, padding=(10, 5))
        buttons.pack(fill="x")
        ttk.Button(buttons, text="Вік +1", command=self.age_plus_one).pack(side="left", padx=3)
        ttk.Button(buttons, text="Оцінка 12", command=self.top_grade).pack(side="left", padx=3)
        ttk.Button(buttons, text="Скинути дані", command=self.reset).pack(side="left", padx=3)

        # ---- Повідомлення про помилку ----
        self.error_label = ttk.Label(self, text="", foreground="red", padding=(10, 0))
        self.error_label.pack(fill="x")

        # ---- Журнал сповіщень моделі ----
        ttk.Label(self, text="Журнал змін моделі:", padding=(10, 5, 10, 0)).pack(anchor="w")
        self.log = tk.Listbox(self, height=6)
        self.log.pack(fill="both", expand=True, padx=10, pady=(0, 10))
        student.subscribe(lambda name, value: self.log.insert(0, f"{name} → {value}"))

    def show_error(self, prop: str, message: str) -> None:
        if message:
            self.errors[prop] = message
        else:
            self.errors.pop(prop, None)
        self.error_label.config(text="  ".join("⚠ " + m for m in self.errors.values()))

    # Змінюємо лише МОДЕЛЬ — віджети ніхто вручну не чіпає
    def age_plus_one(self) -> None:
        try:
            self.student.age += 1
        except ValueError as error:
            self.show_error("age", str(error))

    def top_grade(self) -> None:
        self.student.grade = 12

    def reset(self) -> None:
        self.student.name = "Олена Коваль"
        self.student.age = 19
        self.student.grade = 10


if __name__ == "__main__":
    App(Student("Олена Коваль", 19, 10)).mainloop()
