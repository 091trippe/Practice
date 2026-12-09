"""Перевірка 4 сценаріїв через справжні Model і Controller.
Замість вікна — тестовий View з тими самими методами, що й TaskView.
Запуск: python check_mvc.py"""

from controller import TaskController
from model import TaskModel


class ConsoleView:
    """Тестовий View: друкує те, що показав би у вікні."""

    def set_controller(self, controller):
        self.controller = controller

    def show_tasks(self, lines):
        self.lines = lines
        print("   Список у вікні:", lines if lines else "(порожньо)")

    def show_message(self, text):
        print("   Повідомлення:", text)

    def show_error(self, text):
        print("   Помилка:", text)

    def clear_input(self):
        pass


def main() -> None:
    print("Початковий стан:")
    model = TaskModel()
    view = ConsoleView()
    controller = TaskController(model, view)

    print("\nПеревірка 1: додати два завдання")
    controller.add_task("Підготувати звіт")
    controller.add_task("Купити папір")
    assert len(model.get_tasks()) == 2

    print("\nПеревірка 2: змінити статус першого завдання («Змінити статус»)")
    controller.toggle_status(0)
    assert model.get_tasks()[0].done

    print("\nПеревірка 3: видалити друге завдання («Видалити»)")
    controller.delete_task(1)
    assert [t.title for t in model.get_tasks()] == ["Підготувати звіт"]

    print("\nПеревірка 4: спроба додати порожню назву")
    controller.add_task("   ")
    assert len(model.get_tasks()) == 1

    print("\nДодатково: кнопка без вибраного завдання")
    controller.delete_task(None)

    print("\nУсі 4 перевірки пройдено.")


if __name__ == "__main__":
    main()
