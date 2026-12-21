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


class Title(Scene):
    def __init__(self, game: Game):
        super().__init__(game)
        self.camera = Camera((256, 224))
        self.controls = Controls()

        title = WorldSprite(text_to_image("PAC-MAN: REARRANGEMENT"))
        title.offset.update((128, 64))
        self.add_child(title)

        surf = text_to_image("Play")
        rect = surf.get_rect()
        butt_play = WorldSprite(surf)
        butt_play.offset.update((80 + rect.w / 2, 120))
        self.add_child(butt_play)

        surf = text_to_image("Settings")
        rect = surf.get_rect()
        butt_settings = WorldSprite(surf)
        butt_settings.offset.update((80 + rect.w / 2, 136))
        self.add_child(butt_settings)

        surf = text_to_image("Instructions")
        rect = surf.get_rect()
        butt_instructions = WorldSprite(surf)
        butt_instructions.offset.update((80 + rect.w / 2, 152))
        self.add_child(butt_instructions)

        surf = text_to_image("Highscores")
        rect = surf.get_rect()
        butt_highscores = WorldSprite(surf)
        butt_highscores.offset.update((80 + rect.w / 2, 168))
        self.add_child(butt_highscores)

        surf = text_to_image("Quit")
        rect = surf.get_rect()
        butt_quit = WorldSprite(surf)
        butt_quit.offset.update((80 + rect.w / 2, 184))
        self.add_child(butt_quit)

    def update(self, dt: float) -> bool:
        if not self.active:
            return False
        return super().update(dt)

    def draw(self) -> bool:
        if not self.active:
            return False
        self.game.screen.fill((0, 0, 128))
        return super().draw(self.game.screen, self.camera)

    def handle_key(self, event: Event) -> None:
        if self.controls.action_for(event.key):
            self.next_scene = Level(self.game, 0)
