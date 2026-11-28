from pygame import Vector2, Rect

from ...node import Node


class Snowstorm(Node):
    def __init__(self, borders: Rect, velocity: Vector2) -> None:
        super().__init__()
        