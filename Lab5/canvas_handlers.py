from __future__ import annotations
from tkinter import Canvas, Event
from export_csv import import_csv


class CanvasHandlers:
    def highlight_object(self, index: int, values: tuple) -> None:
        self.canvas.delete("highlight")
        if 0 <= index < len(self.storage):
            self.storage[index].draw(
                self.canvas,
                is_rubber=True,
                tags="highlight",
                padding=4,
                outline="red"
            )

    def on_press(self, new: Event[Canvas]) -> None: 
        self.canvas.delete("highlight")
        self.start_x, self.start_y = new.x, new.y
        self.is_drawing = True
        self.current_shape = (
            self.curr(self.start_x, self.start_y, new.x, new.y)
            if self.curr else None
        )

    def on_motion(self, new: Event[Canvas]) -> None:
        if not self.is_drawing or not self.current_shape:
            return None
        
        self.canvas.delete("rubber_band")
        self.current_shape.coords = (self.start_x, self.start_y, new.x, new.y)
        self.current_shape.draw(self.canvas, is_rubber=True)

    def on_release(self, new: Event[Canvas]) -> None:
        if not self.is_drawing or not self.current_shape:
            return None

        self.canvas.delete('rubber_band')
        self.is_drawing = False
        self.current_shape.coords = (self.start_x, self.start_y, new.x, new.y)

        try:
            self.storage.add(self.current_shape)
            coords = self.current_shape.draw(self.canvas)
            tool_name = self.curr_tool.get() or "Фігура"
            self.table_class.add_row(tool=tool_name, coords=coords)
        except OverflowError as e:
            print(e)
        finally:
            self.current_shape = None

    def import_from_csv(self) -> None:
        data = import_csv()
        if not data:
            return

        self.clear_wnd()
        for name, x1, y1, x2, y2 in data:
            obj_data = self.OBJ.get(name)
            if not obj_data:
                continue

            shape = obj_data['command'](x1, y1, x2, y2)
            try:
                self.storage.add(shape)
                coords = shape.draw(self.canvas) or (x1, y1, x2, y2)
                self.table_class.add_row(tool=name, coords=coords)
            except OverflowError as e:
                print(e)
                break
