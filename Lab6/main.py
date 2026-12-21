from multiprocessing.connection import Client
import subprocess
import sys
import time
from tkinter import *
from tkinter import ttk

from pathlib import Path
from const import PIPE_OBJ2, PIPE_OBJ3
from widgets.menu import MenuClass
from widgets.info import InfoWindow
from widgets.dialog import ParamsDialog

BASE_DIR = Path(__file__).resolve().parent


class MainClass:
    def __init__(self, root: Tk):
        self.root = root
        self.root.title('Lab6')
        self.root.geometry("320x180+20+60")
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

    def send_msg(self, pipe_name: str, msg: str):
        try:
            with Client(pipe_name) as conn:
                conn.send(msg)
                return conn.recv()
        except (OSError, EOFError):
            return None

    def run_obj(self, filename: str, pipe_name: str, msg: str) -> None:
        if self.send_msg(pipe_name, "PING") != "OK":
            subprocess.Popen([sys.executable, str(BASE_DIR / filename)])
            while self.send_msg(pipe_name, "PING") != "OK":
                time.sleep(0.1)
        self.send_msg(pipe_name, msg)

    def open_dialog(self) -> None:
        ParamsDialog(self.root, on_submit=self.run_all)

    def run_all(self, n: int, min_val: float, max_val: float) -> None:
        self.run_obj("object2.py", PIPE_OBJ2, f"RUN {n} {min_val} {max_val}")
        self.run_obj("object3.py", PIPE_OBJ3, "RUN")

    def dismiss(self, window) -> None:
        window.grab_release()
        window.destroy()

    def info_func(self) -> None:
        InfoWindow(dsmiss=self.dismiss)

    def on_close(self) -> None:
        for pipe in (PIPE_OBJ2, PIPE_OBJ3):
            self.send_msg(pipe, "CLOSE")
        self.root.destroy()


if __name__ == "__main__":
    root = Tk()
    app = MainClass(root)
    root.mainloop()
