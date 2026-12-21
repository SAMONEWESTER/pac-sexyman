from dataclasses import dataclass


@dataclass(frozen=True)
class GameEvent:
    pass


@dataclass(frozen=True)
class FrightenGhostsEvent(GameEvent):
    "Ghosts become frightened for ``duration`` seconds."
    duration: float


@dataclass(frozen=True)
class EatDotEvent(GameEvent):
    "A dot was eaten. If ``big``, it was a power pellet."
    player_index: int
    big: bool = False


@dataclass(frozen=True)
class EatFruitEvent(GameEvent):
    "Fruit was eaten."
    player_index: int


@dataclass(frozen=True)
class EatGhostEvent(GameEvent):
    "Ghost was eaten."
    player_index: int


@dataclass(frozen=True)
class CameraShakeEvent(GameEvent):
    "Shake the camera by ``amount``."
    amount: float


@dataclass(frozen=True)
class MenuEvent(GameEvent):
    "Which option in a menu was selected, as a lowercase string."
    option: str
