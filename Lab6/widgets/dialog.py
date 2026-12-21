from tkinter import *
from tkinter import ttk
from typing import Dict

from const import FIELDS


class ParamsDialog:
    def __init__(self, root, on_submit):
        self.on_submit = on_submit
        self.window = Toplevel(root)
        self.window.title('Параметри')
        self.window.geometry("260x180+50+270")

        self.vars: Dict[str, StringVar] = {}
        for item in FIELDS:
            field_name: str = item["name"]
            default_value: str = item["default"]
            self.vars[field_name] = StringVar(value=default_value)

        self.main_func()
        self.window.grab_set()

    def field_func(self, frame, text: str, var: StringVar, row: int) -> None:
        label = ttk.Label(frame, text=text)
        label.grid(row=row, column=0, sticky=W, pady=4)

        entry = ttk.Entry(frame, textvariable=var, width=14)
        entry.grid(row=row, column=1, pady=4)

    def main_func(self) -> None:
        frame = ttk.Frame(self.window, padding=15)
        frame.pack(fill=BOTH, expand=True)

        for row, item in enumerate(FIELDS):
            self.field_func(
                frame=frame,
                text=item["label"],
                var=self.vars[item["name"]],
                row=row
            )

        ttk.Button(frame, text="Так", command=self.submit).grid(
            row=len(FIELDS), column=0, columnspan=2, pady=10
        )

    def submit(self) -> None:
        n = int(self.vars["n"].get())
        min_val = float(self.vars["min"].get())
        max_val = float(self.vars["max"].get())
        self.window.destroy()
        self.on_submit(n, min_val, max_val)
