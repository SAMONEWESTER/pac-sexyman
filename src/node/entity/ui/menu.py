from typing import Iterable

from ....game.events import GameEvent, MenuEvent
from ..entity import Entity
from ...entity.sprite.world_sprite import WorldSprite
from ....resources import render_text


class Menu(Entity):
    def __init__(self, options: Iterable[str], game_events: list[GameEvent]):
        super().__init__()
        self.game_events = game_events
        self.options = [x.lower() for x in options]

        for i, option in enumerate(options):
            button = Entity()
            button.offset.update((0, i * 16))

            surf = render_text(option)
            button_sprite = WorldSprite(surf)
            button_sprite.offset.update((surf.get_rect().w / 2, 8))
            button.add_child(button_sprite)
            self.add_child(button)

        self.selected_index = 0

        self.cursor = Entity()
        surf = render_text('>')
        cursor_sprite = WorldSprite(surf)
        cursor_sprite.offset.update((surf.get_rect().w / 2 - 16, 8))
        self.cursor.add_child(cursor_sprite)
        self.add_child(self.cursor)

    def update(self, dt: float) -> bool:
        if not self.active:
            return False
        self.cursor.offset.update(
            self.cursor.offset.lerp((0, self.selected_index * 16), 0.15))
        return super().update(dt)

    def move(self, direction: int) -> None:
        if not self.active:
            return
        self.selected_index += direction
        self.selected_index %= len(self.options)

    def select(self) -> None:
        if not self.active:
            return
        self.game_events.append(MenuEvent(self.options[self.selected_index]))
