from __future__ import annotations
from abc import ABC, abstractmethod
from typing import List, Tuple, Iterator

from tkinter import Canvas

class PointsShape(ABC):
    def __init__(self, start_x: int, start_y: int, x: int, y: int):
        self.org_x = start_x
        self.org_y = start_y
        self.dx = x 
        self.dy = y

    @property
    def coords(self) -> Tuple[int, int, int, int]: 
        return (self.org_x, self.org_y, self.dx, self.dy)

    @coords.setter
    def coords(self, new_coords: Tuple[int, int, int, int]) -> None: 
        if len(new_coords) == 4:
            self.org_x, self.org_y, self.dx, self.dy = new_coords

    @abstractmethod
    def draw(
        self,
        canvas: Canvas,
        is_rubber: bool = False,
        tags: str | None = None,
        padding: int = 0,
        outline: str | None = "black"
    ):
        pass 
            
class Storage:
    MAX: int = 115 

    def __init__(self): 
        self._shapes: List[PointsShape] = []

    def add(self, other: PointsShape) -> None:
        if not isinstance(other, PointsShape):
            raise TypeError('...')

        if len(self._shapes) >= self.MAX:
            raise OverflowError('...')

        self._shapes.append(other)

    def __len__(self) -> int:
        return len(self._shapes)

    def __iter__(self) -> Iterator[PointsShape]:
        return iter(self._shapes)

    def __getitem__(self, index: int) -> PointsShape:
        return self._shapes[index]

    def remove(self, index: int) -> PointsShape | None:
        if 0 <= index < len(self._shapes):
            return self._shapes.pop(index)
        return None

    def clear(self) -> None:
        self._shapes.clear()