from __future__ import annotations
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from ...game import Game

from pygame.event import Event

from .scene import Scene
from .title import Title
from ..entity.sprite.world_sprite import WorldSprite
from ..entity.camera import Camera
from ...resources import render_text
from ...utils.get_time import get_time
from ...controls import Controls


class Splash(Scene):
    def __init__(self, game: Game):
        super().__init__(game)
        self.camera = Camera((256, 224))
        self.controls = Controls()

        credits = WorldSprite(render_text("A game by"))
        credits.offset.update((128, 80))
        self.add_child(credits)

        credits = WorldSprite(render_text("ekramer (krameraad)"))
        credits.offset.update((128, 112))
        self.add_child(credits)

        credits = WorldSprite(render_text("swester (SAMONE)"))
        credits.offset.update((128, 128))
        self.add_child(credits)

    def update(self, dt: float) -> bool:
        if not self.active:
            return False
        if get_time() > 4.0:
            self.next_scene = Title(self.game)
        return super().update(dt)

    def draw(self) -> bool:
        if not self.active:
            return False
        return super().draw(self.game.screen, self.camera)

    def handle_key(self, event: Event) -> None:
        if self.controls.action_for(event.key):
            self.next_scene = Title(self.game)
