from random import uniform, choice

from pygame import Vector2, Rect

from ...node import Node
from .particle import Particle
from ....resources import ASSETS
from ....utils.get_time import get_time


class Snowstorm(Node):
    def __init__(self, borders: Rect) -> None:
        super().__init__()
        self.borders = borders

        self.multiplier = 1.0
        self.last_spawn_time = 0.0
        self.dust_images = ASSETS.dust['lightblue'], ASSETS.dust['white']

    def update(self, dt: float) -> bool:
        "Returns whether the node is active and should be updated."
        if not self.active:
            return False

        if get_time() - self.last_spawn_time >= 0.01:
            dust = Particle(
                Vector2(uniform(2.0, 3.0), 0.5),
                choice(self.dust_images),
                get_time() * 4.0,
                8.0,
                2.0
            )
            dust.offset = Vector2(
                0,
                uniform(
                    (self.borders.h + self.borders.w) * -0.125,
                    self.borders.h
                )
            )
            self.add_child(dust)
            self.last_spawn_time = get_time()
            for child in self.children:
                if child.offset.x > self.borders.w:
                    child.kill()

        return super().update(dt)
