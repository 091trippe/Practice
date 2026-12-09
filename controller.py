"""CONTROLLER: приймає дії користувача від View, змінює Model і оновлює View."""

from typing import Optional

from model import TaskModel


class TaskController:

    def __init__(self, model: TaskModel, view):
        self.model = model
        self.view = view
        self.view.set_controller(self)
        self.refresh()

    # ---- дії користувача (їх викликає View) ----

    def add_task(self, title: str) -> None:
        try:
            task = self.model.add(title)
        except ValueError as error:
            self.view.show_error(str(error))
            return
        self.refresh()
        self.view.show_message(f"Додано: «{task.title}» — {task.status}.")
        self.view.clear_input()

    def toggle_status(self, index: Optional[int]) -> None:
        if index is None:
            self.view.show_error("Спочатку виберіть завдання у списку.")
            return
        task = self.model.toggle_status(index)
        self.refresh()
        self.view.show_message(f"Статус змінено → «{task.title}» — {task.status}.")

    def delete_task(self, index: Optional[int]) -> None:
        if index is None:
            self.view.show_error("Спочатку виберіть завдання у списку.")
            return
        task = self.model.delete(index)
        self.refresh()
        self.view.show_message(f"Видалено: «{task.title}».")

    # ---- оновлення вікна після кожної дії ----

    def refresh(self) -> None:
        lines = [f"{t.title} — {t.status}" for t in self.model.get_tasks()]
        self.view.show_tasks(lines)
