from multiprocessing.connection import Client
from pathlib import Path
import subprocess
import sys
import time
from tkinter import *
from tkinter import ttk

from const import PIPE_OBJ2, PIPE_OBJ3
from path import BASE_DIR
from widgets.menu import MenuClass
from widgets.info import InfoWindow
from widgets.dialog import ParamsDialog

TITLE = 'Lab6'


class MainClass:
    def __init__(self, root: Tk):
        self.root = root
        self.base_dir = BASE_DIR
        self.pipe_obj2 = PIPE_OBJ2
        self.pipe_obj3 = PIPE_OBJ3
        self.state = "IDLE"

        self.root.title(TITLE)
        self.root.geometry("320x180")
        self.root.option_add("*tearOff", FALSE)
        self.root.protocol("WM_DELETE_WINDOW", self.on_close)

        self.menu_class = MenuClass(
            root=self.root,
            run_fnc=self.open_dialog,
            info_fnc=self.info_func,
            exit_fnc=self.on_close
        )

        self.frame = ttk.Frame(self.root, padding=20)
        self.frame.pack(fill=BOTH, expand=True)

        ttk.Button(
            self.frame, 
            text="Запустити", 
            command=self.open_dialog
        ).pack(pady=8)

    def send_msg(self, pipe_name: str, msg: dict):
        try:
            with Client(pipe_name) as conn:
                conn.send(msg)
                return conn.recv()
        except (OSError, EOFError):
            return None

    def start_obj(self, filename: str, pipe_name: str) -> None:
        if self.send_msg(pipe_name, {"cmd": "PING"}) == "OK":
            return

        subprocess.Popen([sys.executable, str(self.base_dir / filename)])
        while self.send_msg(pipe_name, {"cmd": "PING"}) != "OK":
            time.sleep(0.1)

    def open_dialog(self) -> None:
        ParamsDialog(self.root, on_submit=self.run_all)

    def run_all(self, n: int, min_val: float, max_val: float) -> None:
        self.state = "RUNNING"
        self.root.update()

        self.start_obj("object2.py", self.pipe_obj2)
        self.send_msg(self.pipe_obj2, {"cmd": "RUN", "args": [n, min_val, max_val]})

        self.start_obj("object3.py", self.pipe_obj3)
        self.send_msg(self.pipe_obj3, {"cmd": "RUN"})

        self.state = "READY"

    def dismiss(self, window) -> None:
        window.grab_release()
        window.destroy()

    def info_func(self) -> None:
        InfoWindow(dsmiss=self.dismiss)

    def on_close(self) -> None:
        self.send_msg(self.pipe_obj2, {"cmd": "CLOSE"})
        self.send_msg(self.pipe_obj3, {"cmd": "CLOSE"})
        self.root.destroy()


if __name__ == "__main__":
    root = Tk()
    app = MainClass(root)
    root.mainloop()
