from ....game.events import GameEvent, MenuEvent
from ..entity import Entity


class Menu(Entity):
    def __init__(self, options: list[str], game_events: list[GameEvent]):
        self.game_events = game_events

        for option in options:
            ...  # Build button from option and add each button as a child.

        # Set currently selected option to option 0.
        # Make a cursor object (just an arrow worldsprite).

    def update(self, dt: float) -> bool:
        if not self.active:
            return False
        # Lerp cursor position to the selected option's position.
        return super().update(dt)

    def select(self) -> None:
        if not self.active:
            return
        # Put the currently selected option as a MenuEvent in self.game_events.
        ...

