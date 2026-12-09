"""MODEL: дані завдань і операції з ними. Не знає ні про View, ні про Controller."""

from dataclasses import dataclass


@dataclass
class Task:
    title: str
    done: bool = False

    @property
    def status(self) -> str:
        return "Виконано" if self.done else "Не виконано"


class TaskModel:
    """Єдине джерело даних про завдання."""

    def __init__(self):
        self._tasks: list[Task] = []

    def get_tasks(self) -> list[Task]:
        return list(self._tasks)  # копія: ззовні список не змінити

    def add(self, title: str) -> Task:
        title = title.strip()
        if not title:
            raise ValueError("Назва завдання не може бути порожньою.")
        task = Task(title)
        self._tasks.append(task)
        return task

    def toggle_status(self, index: int) -> Task:
        task = self._get(index)
        task.done = not task.done
        return task

    def delete(self, index: int) -> Task:
        task = self._get(index)
        self._tasks.remove(task)
        return task

    def _get(self, index: int) -> Task:
        if not 0 <= index < len(self._tasks):
            raise IndexError("Завдання не знайдено.")
        return self._tasks[index]
