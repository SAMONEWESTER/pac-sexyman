from __future__ import annotations
from typing import TYPE_CHECKING

from math import pi

import pygame
from pygame.event import Event

from .scene import Scene
from .level import Level
from ...level.maze import Maze
from ...game.events import MenuEvent
from ..entity import Entity
from ..entity.sprite.world_sprite import WorldSprite
from ..entity.float_animation import FloatAnimation, FloatStyle
from ..entity.camera import Camera
from ..entity.ui.menu import Menu
from ...resources import render_text_lines, ASSETS
from ...controls import (
    Action,
    Controls
)
if TYPE_CHECKING:
    from ...game import Game


class Title(Scene):
    def __init__(self, game: Game):
        super().__init__(game)
        self.camera = Camera((256, 224))
        self.controls = Controls()

        self.backgrounds: list[FloatAnimation] = []
        for i in range(2):
            bg = Entity()
            pivot = FloatAnimation(FloatStyle.FLOAT, i * pi, 16, 0.5)
            bg_sprite = WorldSprite(
                Maze((15, 9), 0, None).render(ASSETS.tileset_title))
            bg_sprite.offset.update((120 + i * 480, 112))
            pivot.add_child(bg_sprite)
            bg.add_child(pivot)
            self.add_child(bg)
            self.backgrounds.append(bg)

        title = WorldSprite(ASSETS.title)
        title.offset.update((128, 48))
        self.add_child(title)
        subtitle = WorldSprite(ASSETS.subtitle)
        subtitle.offset.update((128, 68))
        self.add_child(subtitle)

        keys = WorldSprite(render_text_lines(
            "W: up\nS: down\nRight shift: confirm"))
        keys.offset.update((8 + keys.image.get_width() / 2, 192))
        self.add_child(keys)

        self.menu = Menu(
            ["Play", "Instructions", "Highscores", "Quit"],
            self.game_events
        )
        self.menu.offset.update((80, 96))
        self.add_child(self.menu)

    def update(self, dt: float) -> bool:
        if not self.active:
            return False
        for bg in self.backgrounds:
            bg.offset.update((bg.offset.x - 8 * dt, bg.offset.y))
            if bg.offset.x <= -480:
                bg.offset.update((bg.offset.x + 480, bg.offset.y))
        for e in self.game_events:
            if isinstance(e, MenuEvent):
                if e.option == "play":
                    self.next_scene = Level(self.game, 0)
                elif e.option == "quit":
                    pygame.event.post(Event(pygame.QUIT))
        return super().update(dt)

    def draw(self) -> bool:
        if not self.active:
            return False
        return super().draw(self.game.screen, self.camera)

    def handle_key(self, event: Event) -> None:
        action = self.controls.action_for(event.key)
        if action == Action.P1_UP:
            self.menu.move(-1)
        elif action == Action.P1_DOWN:
            self.menu.move(1)
        elif action == Action.P1_CONFIRM:
            self.menu.select()
