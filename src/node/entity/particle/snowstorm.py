from random import uniform, choice

from pygame import Vector2, Rect, Color

from ...node import Node
from .dust import Dust
from ....utils.get_time import get_time


class Snowstorm(Node):
    def __init__(self, borders: Rect, velocity: Vector2) -> None:
        super().__init__()
        self.borders = borders
        self.velocity = velocity
        self.last_spawn_time = 0.0

    def update(self, dt: float) -> bool:
        "Returns whether the node is active and should be updated."
        if not self.active:
            return False

        if get_time() - self.last_spawn_time >= 0.01:
            dust = Dust(
                choice((Color('#FCFCFC'), Color('#B0B0B8'))),
                Vector2(uniform(2.0, 3.0), 0.5),
                5.0,
            )
            dust.offset = Vector2(
                0, uniform(self.borders.h * -0.25, self.borders.h))
            self.add_child(dust)
            self.last_spawn_time = get_time()
            for child in self.children:
                if child.offset.x > self.borders.w:
                    child.kill()

        return super().update(dt)
