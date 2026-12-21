import random
from tkinter import *

from const import PIPE_OBJ2
from pipe_server import PipeServer

COLS = 4


class Object2Class:
    def __init__(self, root: Tk):
        self.root = root
        self.root.title('Object2')
        self.root.geometry("420x340+360+60")

        self.text = Text(self.root, font=("Consolas", 10))
        self.text.pack(fill=BOTH, expand=True, padx=10, pady=10)

        self.server = PipeServer(self.root, PIPE_OBJ2, self.generate_data)

    def generate_data(self, n: str, min_val: str, max_val: str) -> None:
        n, min_val, max_val = int(n), float(min_val), float(max_val)

        values = []
        for _ in range(n):
            num = round(random.uniform(min_val, max_val), 2)
            values.append(num)

        self.text.delete("1.0", END)
        for i, num in enumerate(values, start=1):
            self.text.insert(END, f"{num}\t")
            if i % COLS == 0:
                self.text.insert(END, "\n")

        text = ""
        for num in values:
            text += str(num) + "\n"

        self.root.clipboard_clear()
        self.root.clipboard_append(text)
        self.root.update()
        self.root.lift()


def start_object2() -> None:
    root = Tk()
    app = Object2Class(root)
    root.mainloop()


if __name__ == "__main__":
    start_object2()
