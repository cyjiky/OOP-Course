from multiprocessing.connection import Listener, Client
import threading
import time
from tkinter import Tk
from typing import List


class PipeServer:
    def __init__(self, root: Tk, pipe_name: str, on_command):
        self.root = root
        self.pipe_name = pipe_name
        self.on_command = on_command
        self.running = True
        self.listener = self.listener(pipe_name)

        self.handlers = {
            "PING": None,
            "RUN": self.handle_work,
            "CLOSE": self.handle_close,
        }

        self.root.protocol("WM_DELETE_WINDOW", self.on_window_close)
        threading.Thread(target=self.listen_loop, daemon=True).start()

    def listener(self, pipe_name: str) -> Listener:
        for _ in range(20):
            try:
                return Listener(pipe_name)
            except OSError:
                time.sleep(0.1)
        return Listener(pipe_name)

    def handle_work(self, args: List) -> None:
        done = threading.Event()
        self.root.after(0, self.run_ui, args, done)
        done.wait()

    def run_ui(self, args: List, done: threading.Event) -> None:
        try:
            self.on_command(*args)
        finally:
            done.set()

    def handle_close(self, args: List) -> None:
        self.running = False

    def on_window_close(self) -> None:
        with Client(self.pipe_name) as conn:
            conn.send("CLOSE")
            conn.recv()

    def listen_loop(self) -> None:
        while self.running:
            conn = self.listener.accept()
            with conn:
                cmd, *args = conn.recv().split()
                handler = self.handlers.get(cmd)
                if handler:
                    handler(args)
                conn.send("OK")
        self.listener.close()
        self.root.after(0, self.root.destroy)
