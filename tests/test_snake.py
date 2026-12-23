import sys
import types
from unittest.mock import MagicMock

import pytest

try:
    import tkinter  # noqa: F401
except ImportError:  # some local Pythons ship without Tk; the logic does not need it
    sys.modules["tkinter"] = types.ModuleType("tkinter")
    sys.modules["tkinter"].ALL = "all"

import main


@pytest.fixture(autouse=True)
def fake_window():
    main.window, main.label, main.canvas = MagicMock(), MagicMock(), MagicMock()
    main.score, main.direction, main.moved_direction = 0, "down", "down"


def make_snake(*cells):
    snake = types.SimpleNamespace(coordinates=list(cells), squares=list(range(len(cells))))
    return snake


def food_at(x, y):
    return types.SimpleNamespace(coordinates=[x, y])


def test_moves_one_cell():
    snake = make_snake((100, 100), (100, 50))
    main.next_turn(snake, food_at(0, 0))
    assert snake.coordinates == [(100, 150), (100, 100)]


def test_eating_grows_and_scores():
    snake = make_snake((100, 100))
    main.next_turn(snake, food_at(100, 150))
    assert len(snake.coordinates) == 2
    assert main.score == 1


def test_two_quick_keys_cannot_reverse():
    main.change_direction("left")
    main.change_direction("up")  # the snake has not moved since going down
    assert main.direction == "left"


def test_turn_after_moving():
    main.change_direction("left")
    main.next_turn(make_snake((100, 100)), food_at(0, 0))
    main.change_direction("up")
    assert main.direction == "up"


@pytest.mark.parametrize("cells,hit", [
    ([(0, 0)], False),
    ([(-50, 0)], True),
    ([(0, main.GAME_HEIGHT)], True),
    ([(50, 50), (100, 50), (50, 50)], True),
])
def test_collisions(cells, hit):
    assert main.check_collisions(make_snake(*cells)) is hit


def test_food_is_never_on_the_snake():
    every_cell = main.free_cells([])
    snake = every_cell[:-1]
    assert main.Food(snake).coordinates == list(every_cell[-1])
