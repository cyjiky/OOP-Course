from tkinter import *


class DrawGraph:
    def __init__(self, canvas: Canvas):
        self.canvas = canvas

    def draw_graph(self, values: list[float]) -> None:
        self.canvas.delete("all")
        w, h = 500, 320
        pad = 45

        min_y, max_y = min(values), max(values)
        if min_y == max_y:
            min_y -= 1.0
            max_y += 1.0
        n = len(values)

        def to_px(i, y):
            px = pad + (0 if n == 1 else (i / (n - 1)) * (w - 2 * pad))
            py = h - pad - ((y - min_y) / (max_y - min_y)) * (h - 2 * pad)
            return px, py

        self.canvas.create_line(pad, pad, pad, h - pad, width=2)
        self.canvas.create_line(pad, h - pad, w - pad, h - pad, width=2)

        for i in range(5):
            val = min_y + (max_y - min_y) * (i / 4)
            _, py = to_px(0, val)
            self.canvas.create_text(pad - 8, py, text=f"{val:.1f}", anchor=E, font=("Arial", 8))

        step = max(1, (n - 1) // 6)
        for i in range(0, n, step):
            px, _ = to_px(i, min_y)
            self.canvas.create_text(px, h - pad + 12, text=str(i), font=("Arial", 8))

        points = [to_px(i, y) for i, y in enumerate(values)]
        flat = [c for p in points for c in p]
        self.canvas.create_line(*flat, fill="blue", width=2)

        for px, py in points:
            self.canvas.create_oval(px - 3, py - 3, px + 3, py + 3, fill="red", outline="red")
