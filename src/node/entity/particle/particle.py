from pygame import Vector2, Surface

from ..entity import Entity
from ..sprite.world_sprite import WorldSprite
from ..float_animation import FloatAnimation, FloatStyle
from ....utils.get_time import get_time


class Particle(Entity):
    def __init__(
            self,
            velocity: Vector2,
            image: Surface,
            distortion: float,
            amplitude: float,
            frequency: float
            ) -> None:
        super().__init__()
        self.velocity = velocity

        pivot = FloatAnimation(
            FloatStyle.SWING, get_time() * distortion, amplitude, frequency)
        self.add_child(pivot)

        pivot.add_child(WorldSprite(image))

    def update(self, dt: float) -> bool:
        if not self.active:
            return False

        self.offset += self.velocity

        return super().update(dt)
