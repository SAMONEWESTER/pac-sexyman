"""The maze sprite, built on top of the external maze generator."""

from __future__ import annotations

from random import choice
from collections import deque
from collections.abc import Iterator
from typing import Any

from mazegen import MazeGenerator
from pygame import Surface, Vector2
from pygame.sprite import AbstractGroup, Sprite

from ..config import TILE_SIZE
from ..errors import MazeError
from ..grid import Cell, MOVEMENT_DIRECTIONS
from ..resources import ASSETS, Frames


class Maze(Sprite):
    """Wrapper around the maze generator class, for ease of use.

    Further transforms the maze layout to make it compliant with
    A-Maze-ing specification, and uses a different imperfect maze algorithm.

    Each cell is a 4-bit wall mask, and ``15`` marks a fully closed cell
    that belongs to the 42 pattern.

    Parameters
    ----------
    size: tuple[int, int]
        Width and height of the maze, in cells.
    theme: int
        The theme to use for the maze.
    seed: int
        Generator seed, ``0`` for a random maze.
    *groups: AbstractGroup[Any]
        Sprite groups to add the maze to.

    Raises
    ------
    MazeError
        If the external maze generator fails.
    """

    def __init__(
            self,
            size: tuple[int, int] = (15, 15),
            theme: int = 0,
            seed: int = 0,
            *groups: AbstractGroup[Any],
            ) -> None:
        super().__init__(*groups)
        try:
            mazegen = MazeGenerator(
                *size,
                (0, 0),
                (1, 1),
                perfect=False,
                seed=seed
            )
            mazegen.generate()
        except Exception as err:  # External package: it may raise anything.
            raise MazeError(
                f'the maze generator failed for a {size[0]}x{size[1]} maze'
            ) from err
        self.maze: list[list[int]] = mazegen.maze
        self.size = size
        self.theme = theme

        # Special cell coordinates.
        self.borders = \
            {(x, -1) for x in range(self.w)} | \
            {(-1, y) for y in range(self.h)} | \
            {(x, self.h) for x in range(self.w)} | \
            {(self.w, y) for y in range(self.h)}
        self.closed_cells = set(
            (x, y) for (x, y), cell in self if cell == 15)
        self.forbidden_cells = self.borders | self.closed_cells
        self.corners = (
            (self.w - 1, 0), (0, 0), (self.w - 1, self.h - 1), (0, self.h - 1))

        self.corridors = set(
            (x, y) for (x, y), cell in self if cell in {5, 10})

        # Making the maze nicer with post-processing.
        self.__open_corridors()

        # Cell types stored for convenience.
        self.intersections = set(
            (x, y) for (x, y), cell in self if not cell)
        "Cells with 4 exits."
        self.junctions = set(
            (x, y) for (x, y), cell in self if cell in {1, 2, 4, 8})
        "Cells with 3 exits."
        self.corridors = set(
            (x, y) for (x, y), cell in self if cell in {5, 10})
        "Cells with 2 exits in a straight line."
        self.bends = set(
            (x, y) for (x, y), cell in self if cell in {3, 6, 9, 12})
        "Cells with 2 exits at a 90 degree angle from each other."
        self.dead_ends = set(
            (x, y) for (x, y), cell in self if cell in {7, 11, 13, 14})
        "Cells with 1 exit."

        # Initializing the maze graphics.
        self.render()

    @property
    def w(self) -> int:
        "Width of the maze, in cells."
        return self.size[0]

    @property
    def h(self) -> int:
        "Height of the maze, in cells."
        return self.size[1]

    @property
    def center(self) -> tuple[int, int]:
        "Center of the maze, in cells."
        return (self.w // 2, self.h // 2)

    def render(self, tileset: Frames | None = None) -> Surface:
        if tileset is None:
            tileset = ASSETS.tilesets[self.theme]
            self.image = Surface((self.size[0] * 32, self.size[1] * 32))
            for (x, y), cell in self:
                self.image.blit(tileset[cell], (x * 32, y * 32))
            image = self.image
        else:
            image = Surface((self.size[0] * 32, self.size[1] * 32))
            for (x, y), cell in self:
                image.blit(tileset[cell], (x * 32, y * 32))
        return image

    def nearest_open_cell(self, target: Cell) -> Cell:
        """Return the open cell closest to ``target``.

        Parameters
        ----------
        target: Cell
            The wanted cell, which may be closed.
        """
        def distance(cell: Cell) -> int:
            return (cell[0] - target[0]) ** 2 + (cell[1] - target[1]) ** 2

        return min(
            ((x, y) for (x, y), _ in self if (x, y) not in self.closed_cells),
            key=distance
        )

    def distances_from(self, start: Cell) -> dict[Cell, int]:
        """Walking distance, in cells, from ``start`` to every reachable cell.

        A breadth-first search that only passes through open walls.

        Parameters
        ----------
        start: Cell
            The cell to measure from.
        """
        result = {start: 0}
        queue = deque([start])
        while queue:
            x, y = queue.popleft()
            for d in MOVEMENT_DIRECTIONS:
                if self[x, y] & d.wall:
                    continue
                neighbour = (x + d.dx, y + d.dy)
                if neighbour not in result:
                    result[neighbour] = result[(x, y)] + 1
                    queue.append(neighbour)
        return result

    @staticmethod
    def cell_center(cell: Cell) -> Vector2:
        """Return the pixel position of the center of a cell.

        Parameters
        ----------
        cell: Cell
            The cell as ``(x, y)``.
        """
        return Vector2(cell[0] * TILE_SIZE + TILE_SIZE // 2,
                       cell[1] * TILE_SIZE + TILE_SIZE // 2)

    @staticmethod
    def snap_to_cell(position: tuple[float, float]) -> Cell:
        """Return the cell containing a pixel position.

        Parameters
        ----------
        pos: tuple[float, float]
            The pixel position as ``(x, y)``.
        """
        return int(position[0] // TILE_SIZE), int(position[1] // TILE_SIZE)

    def __open_corners(self) -> None:
        "Open the maze corners, so they are never dead ends."
        # Top left.
        self[0, 0] = 9
        self[1, 0] &= 7
        self[0, 1] &= 14

        # Top right.
        self[self.w - 1, 0] = 3
        self[self.w - 2, 0] &= 13
        self[self.w - 1, 1] &= 14

        # Bottom left.
        self[0, self.h - 1] = 12
        self[1, self.h - 1] &= 7
        self[0, self.h - 2] &= 11

        # Bottom right.
        self[self.w - 1, self.h - 1] = 6
        self[self.w - 2, self.h - 1] &= 13
        self[self.w - 1, self.h - 2] &= 11

    def __open_dead_ends(self) -> None:
        "Open all dead ends into straight corridors."
        for (x, y), cell in self:
            if cell == 7 and (x + 1, y) not in self.forbidden_cells:
                self[x, y] = 5
                self[x + 1, y] &= 7
            elif cell == 11 and (x, y - 1) not in self.forbidden_cells:
                self[x, y] = 10
                self[x, y - 1] &= 11
            elif cell == 13 and (x - 1, y) not in self.forbidden_cells:
                self[x, y] = 5
                self[x - 1, y] &= 13
            elif cell == 14 and (x, y + 1) not in self.forbidden_cells:
                self[x, y] = 10
                self[x, y + 1] &= 14

    def __open_corridors(self) -> None:
        "Create some holes in the sides of corridors throughout the maze."
        for c in self.corridors:
            d = choice(MOVEMENT_DIRECTIONS)
            dest = (c[0] + d.dx, c[1] + d.dy)
            if dest in self.forbidden_cells or self[dest] in {1, 2, 4, 8}:
                continue
            self[c] &= 15 - d.wall
            self[dest] &= 15 - d.opposite.wall

    def __iter__(self) -> Iterator[tuple[tuple[int, int], int]]:
        "Iterate over ``((x, y), cell)`` pairs."
        for y, row in enumerate(self.maze):
            for x, cell in enumerate(row):
                yield (x, y), cell

    def __getitem__(self, k: tuple[int, int]) -> int:
        "Get a cell from the maze."
        return self.maze[k[1]][k[0]]

    def __setitem__(self, k: tuple[int, int], v: int) -> None:
        "Set a cell in the maze."
        self.maze[k[1]][k[0]] = v
