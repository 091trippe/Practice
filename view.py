"""VIEW: вікно tkinter. Лише показує дані й передає дії користувача контролеру.
Список завдань тут не зберігається, логіки додавання/зміни/видалення немає."""

import tkinter as tk
from tkinter import ttk


class TaskView(tk.Tk):

    def __init__(self):
        super().__init__()
        self.title("Список завдань (MVC)")
        self.geometry("460x360")
        self.controller = None

        top = ttk.Frame(self, padding=10)
        top.pack(fill="x")
        self.title_entry = ttk.Entry(top)
        self.title_entry.pack(side="left", fill="x", expand=True)
        self.title_entry.bind("<Return>", lambda _e: self._on_add())
        ttk.Button(top, text="Додати", command=self._on_add).pack(side="left", padx=(5, 0))

        self.listbox = tk.Listbox(self, height=10)
        self.listbox.pack(fill="both", expand=True, padx=10)

        buttons = ttk.Frame(self, padding=10)
        buttons.pack(fill="x")
        ttk.Button(buttons, text="Змінити статус", command=self._on_toggle).pack(side="left")
        ttk.Button(buttons, text="Видалити", command=self._on_delete).pack(side="left", padx=5)

        self.message_label = ttk.Label(self, text="", padding=(10, 0, 10, 10))
        self.message_label.pack(fill="x")

    def set_controller(self, controller) -> None:
        self.controller = controller

    # ---- події: просто передаємо контролеру ----

    def _selected_index(self):
        selection = self.listbox.curselection()
        return selection[0] if selection else None

    def _on_add(self) -> None:
        self.controller.add_task(self.title_entry.get())

    def _on_toggle(self) -> None:
        self.controller.toggle_status(self._selected_index())

    def _on_delete(self) -> None:
        self.controller.delete_task(self._selected_index())

    # ---- методи, які викликає контролер ----

    def show_tasks(self, lines: list[str]) -> None:
        self.listbox.delete(0, "end")
        for line in lines:
            self.listbox.insert("end", line)

    def show_message(self, text: str) -> None:
        self.message_label.config(text=text, foreground="green")

    def show_error(self, text: str) -> None:
        self.message_label.config(text="Помилка: " + text, foreground="red")

    def clear_input(self) -> None:
        self.title_entry.delete(0, "end")
