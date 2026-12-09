"""GUI (tkinter) для таблиці students у SQLite: додати, показати, редагувати, видалити."""

import tkinter as tk
from pathlib import Path
from tkinter import messagebox, ttk

from database import StudentDatabase

DB_FILE = Path(__file__).with_name("students.db")


class App(tk.Tk):

    def __init__(self, db: StudentDatabase):
        super().__init__()
        self.db = db
        self.title("Студенти — SQLite")
        self.geometry("560x420")

        # --- поля введення ---
        form = ttk.Frame(self, padding=10)
        form.pack(fill="x")
        self.name_var = tk.StringVar()
        self.group_var = tk.StringVar()
        self.average_var = tk.StringVar()
        for row, (label, var) in enumerate([("Ім'я:", self.name_var),
                                            ("Група:", self.group_var),
                                            ("Середній бал:", self.average_var)]):
            ttk.Label(form, text=label).grid(row=row, column=0, sticky="w", pady=2)
            ttk.Entry(form, textvariable=var, width=40).grid(row=row, column=1, pady=2)

        # --- кнопки ---
        buttons = ttk.Frame(self, padding=(10, 0))
        buttons.pack(fill="x")
        ttk.Button(buttons, text="Додати", command=self.on_add).pack(side="left", padx=3)
        ttk.Button(buttons, text="Показати всі", command=self.refresh).pack(side="left", padx=3)
        ttk.Button(buttons, text="Зберегти зміни", command=self.on_update).pack(side="left", padx=3)
        ttk.Button(buttons, text="Видалити", command=self.on_delete).pack(side="left", padx=3)

        # --- таблиця ---
        columns = ("id", "name", "group", "average")
        self.table = ttk.Treeview(self, columns=columns, show="headings", height=10)
        for col, text, width in [("id", "ID", 50), ("name", "Ім'я", 220),
                                 ("group", "Група", 100), ("average", "Середній бал", 110)]:
            self.table.heading(col, text=text)
            self.table.column(col, width=width, anchor="w" if col == "name" else "center")
        self.table.pack(fill="both", expand=True, padx=10, pady=10)
        self.table.bind("<<TreeviewSelect>>", self.on_select)

        self.status = ttk.Label(self, text="", padding=(10, 0, 10, 10))
        self.status.pack(fill="x")

        self.refresh()

    # ---------- допоміжні ----------

    def read_form(self):
        """Перевіряє поля форми. Повертає (name, group, average) або None."""
        name = self.name_var.get().strip()
        group = self.group_var.get().strip()
        if not name or not group:
            messagebox.showwarning("Помилка введення", "Заповніть ім'я та групу.")
            return None
        try:
            average = float(self.average_var.get().replace(",", "."))
        except ValueError:
            messagebox.showwarning("Помилка введення", "Середній бал має бути числом.")
            return None
        if not 0 <= average <= 100:
            messagebox.showwarning("Помилка введення", "Середній бал має бути від 0 до 100.")
            return None
        return name, group, average

    def selected_id(self):
        selection = self.table.selection()
        if not selection:
            messagebox.showinfo("Немає вибору", "Спочатку виберіть запис у таблиці.")
            return None
        return int(self.table.item(selection[0], "values")[0])

    def clear_form(self) -> None:
        for var in (self.name_var, self.group_var, self.average_var):
            var.set("")

    # ---------- обробники ----------

    def refresh(self) -> None:
        for row in self.table.get_children():
            self.table.delete(row)
        rows = self.db.get_all()
        for record in rows:
            self.table.insert("", "end", values=record)
        self.status.config(text=f"Записів у базі: {len(rows)}")

    def on_select(self, _event=None) -> None:
        selection = self.table.selection()
        if selection:
            _, name, group, average = self.table.item(selection[0], "values")
            self.name_var.set(name)
            self.group_var.set(group)
            self.average_var.set(average)

    def on_add(self) -> None:
        data = self.read_form()
        if data:
            new_id = self.db.add(*data)
            self.clear_form()
            self.refresh()
            self.status.config(text=f"Додано запис з ID {new_id}.")

    def on_update(self) -> None:
        student_id = self.selected_id()
        if student_id is None:
            return
        data = self.read_form()
        if data:
            self.db.update(student_id, *data)
            self.refresh()
            self.status.config(text=f"Запис з ID {student_id} змінено.")

    def on_delete(self) -> None:
        student_id = self.selected_id()
        if student_id is None:
            return
        if messagebox.askyesno("Підтвердження", f"Видалити запис з ID {student_id}?"):
            self.db.delete(student_id)
            self.clear_form()
            self.refresh()
            self.status.config(text=f"Запис з ID {student_id} видалено.")


def main() -> None:
    db = StudentDatabase(DB_FILE)
    try:
        App(db).mainloop()
    finally:
        db.close()


if __name__ == "__main__":
    main()
