from tkinter import *

from const import PIPE_OBJ3
from widgets.draw import DrawGraph
from pipe_server import PipeServer


class Object3Class:
    def __init__(self, root: Tk):
        self.root = root
        self.root.title('Object3')
        self.root.geometry("540x360+800+60")

        self.canvas = Canvas(self.root, bg="white", width=520, height=340, relief="groove", bd=1)
        self.canvas.pack(fill=BOTH, expand=True, padx=10, pady=10)

        self.draw = DrawGraph(self.canvas)
        self.server = PipeServer(self.root, PIPE_OBJ3, self.read_and_draw)

    def read_and_draw(self) -> None:
        raw = self.root.clipboard_get()
        values = []
        for x in raw.split():
            values.append(float(x))

        self.draw.draw_graph(values)
        self.root.lift()


if __name__ == "__main__":
    root = Tk()
    app = Object3Class(root)
    root.mainloop()
