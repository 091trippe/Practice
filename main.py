"""GUI (tkinter): лише приймає дані, викликає OrderService і показує результат."""

import tkinter as tk
from tkinter import ttk

from order_service import OrderService, OrderValidationError


def fmt(value: float) -> str:
    """Число без зайвого «.0»: 1080.0 → 1080, 10.5 → 10.5."""
    return f"{value:g}"


class OrderWindow(tk.Tk):

    def __init__(self, service: OrderService):
        super().__init__()
        self.service = service
        self.title("Розрахунок замовлення")
        self.geometry("380x220")

        form = ttk.Frame(self, padding=15)
        form.pack(fill="both", expand=True)

        ttk.Label(form, text="Сума, грн:").grid(row=0, column=0, sticky="w", pady=4)
        self.amount_entry = ttk.Entry(form, width=20)
        self.amount_entry.grid(row=0, column=1, pady=4)

        ttk.Label(form, text="Знижка, %:").grid(row=1, column=0, sticky="w", pady=4)
        self.discount_entry = ttk.Entry(form, width=20)
        self.discount_entry.grid(row=1, column=1, pady=4)

        ttk.Button(form, text="Розрахувати", command=self.on_calculate).grid(
            row=2, column=0, columnspan=2, pady=10)

        self.result_label = ttk.Label(form, text="", font=("Segoe UI", 11, "bold"))
        self.result_label.grid(row=3, column=0, columnspan=2)

    def on_calculate(self) -> None:
        # 1) взяти дані з полів  2) викликати сервіс  3) показати результат
        try:
            result = self.service.calculate_from_text(
                self.amount_entry.get(), self.discount_entry.get())
        except OrderValidationError as error:
            self.result_label.config(text=f"Помилка: {error}", foreground="red")
            return
        self.result_label.config(
            foreground="green",
            text=f"Знижка: {fmt(result.savings)} грн\nДо сплати: {fmt(result.total)} грн")


if __name__ == "__main__":
    OrderWindow(OrderService()).mainloop()
