from pygame import Vector2, Color, Surface

from ..entity import Entity
from ..sprite.world_sprite import WorldSprite
from ..float_animation import FloatAnimation, FloatStyle
from ....utils.get_time import get_time


class Dust(Entity):
    def __init__(
            self,
            color: Color,
            velocity: Vector2,
            life: float
            ) -> None:
        super().__init__()
        self.velocity = velocity
        self.life = life

        pivot = FloatAnimation(FloatStyle.SWING, get_time() * 4.0, 8.0, 2.0)
        self.add_child(pivot)

        image = Surface((2, 2))
        image.fill(color)
        pivot.add_child(WorldSprite(image))

    def update(self, dt: float) -> bool:
        if not self.active:
            return False

        self.offset += self.velocity
        # if get_time() - self.start_time > self.life:
        #     self.kill()
        #     return False

        return super().update(dt)
