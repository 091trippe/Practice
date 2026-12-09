"""Механізм зв'язування даних (Data Binding) між властивістю моделі
і змінною tkinter (StringVar), до якої прив'язаний віджет."""

from typing import Callable, Optional

from model import ObservableModel


class Binding:
    """Зв'язок «властивість моделі ↔ змінна інтерфейсу».

    mode="TwoWay" — зміни йдуть в обидва боки (поле введення);
    mode="OneWay" — лише з моделі в інтерфейс (мітка тільки для читання).
    Змінна var має методи get(), set(), trace_add() — як tk.StringVar.
    """

    def __init__(self, model: ObservableModel, prop: str, var, mode: str = "TwoWay",
                 on_error: Optional[Callable[[str, str], None]] = None):
        self.model = model
        self.prop = prop
        self.var = var
        self.on_error = on_error or (lambda prop, message: None)
        self._updating = False

        # Модель → інтерфейс: підписка на сповіщення моделі
        model.subscribe(self._model_changed)
        # Початкове значення
        self._push_to_view(getattr(model, prop))

        # Інтерфейс → модель: стеження за змінною віджета
        if mode == "TwoWay":
            var.trace_add("write", self._view_changed)

    def _push_to_view(self, value) -> None:
        self._updating = True
        try:
            self.var.set(str(value))
        finally:
            self._updating = False

    def _model_changed(self, name: str, value) -> None:
        # Не перезаписуємо поле, якщо в ньому вже той самий текст
        # (інакше під час набору збивався б курсор)
        if name == self.prop and self.var.get() != str(value):
            self._push_to_view(value)

    def _view_changed(self, *_args) -> None:
        if self._updating:  # зміну зробила сама прив'язка — не повертаємо назад
            return
        try:
            setattr(self.model, self.prop, self.var.get())  # перевірка в сеттері моделі
            self.on_error(self.prop, "")                      # помилки немає
        except ValueError as error:
            self.on_error(self.prop, str(error))              # модель не змінюється
