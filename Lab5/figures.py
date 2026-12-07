from tkinter import Canvas
from shapes import PointsShape
from typing import Tuple
import math

class Point(PointsShape):
    def draw(
        self, 
        canvas: Canvas, 
        fill: str | bool = "black", 
        radius: int = 2,
        dash: Tuple[int, int] | None = None,
        tags: str | None = None,
        is_rubber: bool = False,
        padding: int = 0,
        outline: str | None = "black"
    ) -> Tuple[int, int, int, int] | None:
        if is_rubber and not padding:
            return None
        if is_rubber:
            dash = (4, 2)
            fill = None
            tags = tags or "rubber_band"
        r = radius + padding
        canvas.create_oval(
            self.org_x - r, 
            self.org_y - r, 
            self.org_x + r, 
            self.org_y + r, 
            fill=fill, 
            outline=outline,
            tags=tags,
            dash=dash
        )
        return (self.org_x, self.org_y, self.org_x, self.org_y)

class Line(PointsShape):
    def draw(
        self, 
        canvas: Canvas, 
        fill: str | None = "purple",
        dash: Tuple[int, int] | None = None,
        tags: str | None = None,
        is_rubber: bool = False,
        padding: int = 0,
        outline: str | None = "black"
    ) -> Tuple[int, int, int, int]:
        if is_rubber:
            dash = (4, 2)
            fill = outline
            tags = tags or "rubber_band"
        canvas.create_line(
            *self.coords,
            dash=dash,
            fill=fill,
            tags=tags,
            width=padding or 1
        )
        return self.coords


class Ellipse(PointsShape):
    def draw(
        self, 
        canvas: Canvas,
        dash: Tuple[int, int] | None = None,
        tags: str | None = None,
        outline: str | None = "black",
        fill: str | None = 'light sky blue',
        is_rubber: bool = False,
        padding: int = 0
    ) -> Tuple[int, int, int, int]:
        if is_rubber:
            dash = (4, 2)
            tags = tags or "rubber_band"
            fill = None
        self.org_x, self.org_y, dx, dy = self.coords
        dx2 = 2 * self.org_x - dx 
        dy2 = 2 * self.org_y - dy
        if padding:
            x1, x2 = min(dx, dx2) - padding, max(dx, dx2) + padding
            y1, y2 = min(dy, dy2) - padding, max(dy, dy2) + padding
        else:
            x1, y1, x2, y2 = dx, dy, dx2, dy2
        canvas.create_oval(
            x1, y1, x2, y2, 
            dash=dash, 
            tags=tags,
            outline=outline, 
            fill=fill
        )
        return self.coords

class Rectangle(PointsShape):
    def draw(
        self, 
        canvas: Canvas, 
        fill: str | bool = 'pink',
        dash: Tuple[int, int] | None = None,
        tags: str | None = None,
        outline: str | None = "black",
        is_rubber: bool = False,
        padding: int = 0
    ) -> Tuple[int, int, int, int]:
        if is_rubber:
            dash = (4, 2)
            tags = tags or "rubber_band"
            fill = None
        x1, y1, x2, y2 = self.coords
        if padding:
            x1, x2 = min(x1, x2) - padding, max(x1, x2) + padding
            y1, y2 = min(y1, y2) - padding, max(y1, y2) + padding
        canvas.create_rectangle(
            x1, y1, x2, y2, 
            dash=dash, 
            tags=tags,
            outline=outline, 
            fill=fill
        )
        return self.coords

class LineConnector(Line, Point):
    def draw(
        self, 
        canvas: Canvas, 
        point_fill: str | bool = None, 
        line_fill: str | bool = None, 
        dash: Tuple[int, int] | None = None,
        tags: str | None = None,
        r=8,
        is_rubber: bool = False,
        padding: int = 0,
        outline: str | None = "black"
        ) -> Tuple[int, int, int, int] | None:
        if is_rubber:
            dash = (4, 2)
            tags = tags or "rubber_band"
            point_fill = None
            line_fill = outline
        x1, y1, x2, y2 = self.coords
        _old_coords = self.coords
        self.org_x, self.org_y = x1, y1
        Point.draw(
            self, 
            canvas, 
            radius=r + padding, 
            fill=point_fill,
            dash=dash, 
            tags=tags,
            outline=outline
        )

        dx = x2 - x1
        dy = y2 - y1 
        distance = math.hypot(dx, dy) # відстань між точками

        if distance > 2 * r:
            new_x1 = x1 + r * (dx / distance)
            new_y1 = y1 + r * (dy / distance)
        else: 
            self.coords = _old_coords
            return None 
        
        self.coords = (new_x1, new_y1, x2, y2)
        Line.draw(
            self, 
            canvas, 
            line_fill,
            dash=dash, 
            tags=tags,
            padding=padding
        )
        
        self.coords = _old_coords

        new_org_x2 = x2 + r * (dx / distance)
        new_org_y2 = y2 + r * (dy / distance)
        self.org_x, self.org_y = new_org_x2, new_org_y2
        Point.draw(
            self, 
            canvas, 
            radius=r + padding, 
            fill=point_fill,
            dash=dash, 
            tags=tags,
            outline=outline
        )
        self.coords = _old_coords
        return _old_coords

class Cube(Rectangle, Line):
    def draw(
        self, 
        canvas: Canvas,
        dash: Tuple[int, int] | None = None,
        tags: str | None = None,
        is_rubber: bool = False,
        padding: int = 0,
        outline: str | None = "black"
    ) -> Tuple[int, int, int, int]:
        if is_rubber:
            dash = (4, 2)
            tags = tags or "rubber_band"
        x1, y1, x2, y2 = self.coords
        _old_coords = self.coords
        if padding:
            x1, x2 = min(x1, x2) - padding, max(x1, x2) + padding
            y1, y2 = min(y1, y2) - padding, max(y1, y2) + padding
            self.coords = (x1, y1, x2, y2)
        
        offset_x, offset_y = 15, -15
        x1_2, y1_2, x2_2, y2_2 = x1 + offset_x, y1 + offset_y, x2 + offset_x, y2 + offset_y
        Rectangle.draw(
            self, 
            canvas, 
            fill=None,
            dash=dash,
            tags=tags,
            outline=outline
        )

        arr_1 = [(x1, y1), (x2, y1), (x2, y2), (x1, y2)]
        arr_2 = [(x1_2, y1_2), (x2_2, y1_2), (x2_2, y2_2), (x1_2, y2_2)]

        for (c1_x, c1_y), (c2_x, c2_y) in zip(arr_1, arr_2):
            self.coords = (c1_x, c1_y, c2_x, c2_y)
            Line.draw(
                self, 
                canvas, 
                fill=outline,
                dash=dash,
                tags=tags
            )

        self.coords = (x1_2, y1_2, x2_2, y2_2)
        Rectangle.draw(
            self, 
            canvas, 
            fill=None,
            dash=dash,
            tags=tags,
            outline=outline
        )
        
        self.coords = _old_coords
        return _old_coords