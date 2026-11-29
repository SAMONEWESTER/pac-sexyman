from __future__ import annotations
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from ...game import Game

from pygame.event import Event

from .scene import Scene
from .level import Level
from ..entity.sprite.world_sprite import WorldSprite
from ..entity.camera import Camera
from ...resources import text_to_image
from ...utils.get_time import get_time
from ...controls import Controls


class Splash(Scene):
    def __init__(self, game: Game):
        super().__init__(game)
        self.camera = Camera((256, 256))
        self.controls = Controls()

        title = WorldSprite(text_to_image("PAC-MAN: REARRANGEMENT"))
        title.offset.update((128, 120))
        self.add_child(title)

        credits = WorldSprite(text_to_image("by swester and ekramer"))
        credits.offset.update((128, 136))
        self.add_child(credits)

    def update(self, dt: float) -> bool:
        if not self.active:
            return False
        if get_time() > 4.0:
            self.next_scene = Level(self.game, 0)
        return super().update(dt)

    def draw(self) -> bool:
        if not self.active:
            return False
        return super().draw(self.game.screen, self.camera)

    def handle_key(self, event: Event) -> None:
        if self.controls.action_for(event.key):
            self.next_scene = Level(self.game, 0)
