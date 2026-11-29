from random import uniform, choice

from pygame import Vector2, Rect

from ...node import Node
from .particle import Particle
from ....resources import ASSETS
from ....utils.get_time import get_time


class SuspendedDust(Node):
    def __init__(self, borders: Rect) -> None:
        super().__init__()
        self.borders = borders

        self.multiplier = 1.0
        self.last_spawn_time = 0.0
        self.dust_images = ASSETS.dust['black'], ASSETS.dust['gray']

    def update(self, dt: float) -> bool:
        "Returns whether the node is active and should be updated."
        if not self.active:
            return False

        if get_time() - self.last_spawn_time >= 0.25:
            dust = Particle(
                Vector2(uniform(-0.125, 0.125), uniform(-0.1, 0.1)),
                choice(self.dust_images),
                get_time() * 2.0,
                16.0,
                0.25
            )
            dust.offset = Vector2(
                uniform(32, self.borders.w - 32),
                uniform(32, self.borders.h - 32)
            )
            self.add_child(dust)
            self.last_spawn_time = get_time()
            for child in self.children:
                if get_time() - child.start_time >= 10.0:
                    child.kill()

        return super().update(dt)
