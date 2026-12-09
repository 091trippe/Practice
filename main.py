"""Точка входу: з'єднує Model, View і Controller."""

from controller import TaskController
from model import TaskModel
from view import TaskView


def main() -> None:
    view = TaskView()
    TaskController(TaskModel(), view)
    view.mainloop()


if __name__ == "__main__":
    main()
