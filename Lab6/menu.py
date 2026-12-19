from tkinter import *
from tkinter import ttk


class MenuClass:
    def __init__(self, root, run_fnc=None, info_fnc=None, exit_fnc=None):
        self.root = root
        self.run_fnc = run_fnc
        self.info_fnc = info_fnc
        self.exit_fnc = exit_fnc
        self.build_menu()

    def build_menu(self) -> None:
        main_menu = Menu(self.root)
        file_menu = Menu(main_menu)

        MENU = [
            {"name": 'Файл', "command": None, "menu": file_menu},
            {"name": 'Довідка', "command": self.info_fnc, "menu": None},
        ]

        # main_menu
        for item in MENU:
            main_menu.add_cascade(
                label=item["name"],
                command=item["command"],
                menu=item["menu"]
            )

        # file_menu
        file_menu.add_command(label="Виконати", command=self.run_fnc)
        file_menu.add_separator()
        file_menu.add_command(label="Вихід", command=self.exit_fnc)

        self.root.config(menu=main_menu)
