from __future__ import annotations
from threading import Lock
from pathlib import Path 
from typing import Type, Any, Dict
from tkinter import *


from shapes import Storage
from figures import (
    Point, Line, 
    Rectangle, Ellipse, 
    LineConnector, Cube
)
from info import InfoWindow
from widgets.menu import MenuClass
from widgets.toolbar import ToolbarClass
from widgets.table import TableClass
from canvas_handlers import CanvasHandlers
from export_csv import export_to_csv
from path import LOGO_DIR

TITLE = 'Графічний редактор'
ShapeType = type[Point | Line | Rectangle | Ellipse]

class SingletonMeta(type):
    _instances: Dict[Type, Any] = {}
    _lock: Lock = Lock()

    # https://gorschal.github.io/algobook/md/singleton/
    def __call__(cls, *args, **kwds) -> Any:
        if cls not in cls._instances:
            with cls._lock:
                if cls not in cls._instances:
                    instance = super().__call__(*args, **kwds)
                    cls._instances[cls] = instance
        return cls._instances[cls]

class MainClass(CanvasHandlers, metaclass=SingletonMeta):
    def __init__(self, root: Tk):
        self.root = root 
        self.root.title(TITLE)
        self.root.geometry("500x300") 
        self.root.option_add("*tearOff", FALSE)

        self.logo_point = PhotoImage(file=LOGO_DIR / "point.png")
        self.logo_line = PhotoImage(file=LOGO_DIR / "line.png")
        self.logo_rectangle = PhotoImage(file=LOGO_DIR / "rectangle.png")
        self.logo_ellipse = PhotoImage(file=LOGO_DIR / "ellipse.png")
        self.line_connector = PhotoImage(file=LOGO_DIR / "line_connector.png")
        self.logo_cube = PhotoImage(file=LOGO_DIR / "cube.png")

        self.OBJ = {
            'Крапка': {'command': Point, 'img': self.logo_point},
            'Лінія': {'command': Line, 'img': self.logo_line},
            'Прямокутник': {'command': Rectangle, 'img': self.logo_rectangle},
            'Еліпс': {'command': Ellipse, 'img': self.logo_ellipse},
            'Лінія з кружечками': {'command': LineConnector, 'img': self.line_connector},
            'Куб': {'command': Cube, 'img': self.logo_cube},
        }

        self.storage = Storage()
        self.curr: ShapeType | None = None
        self.current_shape = None
        self.start_x: int = 0 
        self.start_y: int = 0
        self.is_drawing: bool = False
        self.curr_tool: StringVar = StringVar(value='')

        self.toolbar_class = ToolbarClass(
            root, 
            self.OBJ, 
            self.set_obj,
            curr_tool=self.curr_tool
        )

        self.canvas = Canvas(
            bg="white", 
            width=550, 
            height=330, 
            relief="groove", 
            bd=1
        )
        self.canvas.pack(
            fill=BOTH, 
            expand=True, 
            padx=10, 
            pady=10
        )

        self.table_class = TableClass(
            root=root,
            coords=(0, 0, 0, 0),
            tools=[],
            on_select=self.highlight_object,
            on_remove=self.remove_object
        )

        self.menu_class = MenuClass(
            root=root, 
            obj=self.OBJ, 
            set_fnc=self.set_obj, 
            clear_fnc=self.clear_wnd, 
            info_fnc=self.info_func,
            curr_tool=self.curr_tool,
            table_fnc=self.table_class.toggle,
            export_fnc=self.export_csv,
            import_fnc=self.import_from_csv
        )

        self.canvas.bind("<Button-1>", self.on_press)
        self.canvas.bind("<B1-Motion>", self.on_motion)
        self.canvas.bind("<ButtonRelease-1>", self.on_release)

    def set_obj(self, name: str = None, curr_tool: StringVar = '') -> None:
        obj_data = self.OBJ.get(name, {})
        self.curr = obj_data.get('command')
        if curr_tool:
            curr_tool.set(name)

        tool_value = curr_tool.get() if curr_tool else ''
        self.root.title(f'{TITLE} - {tool_value}')
        self.notify("TOOL_CHANGED", name)

    def notify(self, message: str = None, *args) -> None:
        pass 

    def dismiss(self, window) -> None:
        window.grab_release() 
        window.destroy()

    def clear_wnd(self) -> None:
        self.storage.clear()
        self.canvas.delete('all')
        self.table_class.clear()

    def export_csv(self) -> None:
        export_to_csv(self.table_class.arr)

    def info_func(self) -> None:
        InfoWindow(dsmiss=self.dismiss) 

    def remove_object(self, index: int) -> None:
        self.canvas.delete("highlight")
        self.storage.remove(index)
        self.redraw_all()

    def redraw_all(self) -> None:
        self.canvas.delete('all')
        for shape in self.storage:
            shape.draw(self.canvas)

if __name__ == "__main__":
    root = Tk()
    app1 = MainClass(root)

    # check
    # app2 = MainClass(root)
    # print(app1 is app2)

    root.mainloop()
