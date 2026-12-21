from multiprocessing.connection import Listener
import threading
from tkinter import Tk
from typing import List, Dict


class PipeServer:
    def __init__(self, root: Tk, pipe_name: str, on_command):
        self.root = root
        self.on_command = on_command
        self.listener = Listener(pipe_name)
        self.running = True

        self.handlers = {
            "PING": None,
            "RUN": self.handle_work,
            "CLOSE": self.handle_close,
        }

        threading.Thread(target=self.listen_loop, daemon=True).start()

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

    def listen_loop(self) -> None:
        while self.running:
            conn = self.listener.accept()
            with conn:
                data: Dict = conn.recv()
                handler = self.handlers.get(data["cmd"])
                if handler:
                    handler(data.get("args", []))
                conn.send("OK")
        self.listener.close()
        self.root.after(0, self.root.destroy)
