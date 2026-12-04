from pathlib import Path

import pytest

from python_utils.fileparsers import parse_arraygrid
from python_utils.grids import ArrayGrid, Coordinate
from scripts import day03

INPUTS = Path(__file__).parent / "inputs"


def example_path(filename: str) -> str:
    return str(INPUTS / filename)


def load_grid(filename: str) -> ArrayGrid:
    return parse_arraygrid(example_path(filename))


ONE_SQUARE_A = load_grid("day_03_test_01.txt")
ONE_SQUARE_B = load_grid("day_03_test_02.txt")
ONE_SQUARE_C = load_grid("day_03_test_03.txt")
ONE_SQUARE_D = load_grid("day_03_test_04.txt")
TWO_SQUARES_A = load_grid("day_03_test_05.txt")
TWO_SQUARES_B = load_grid("day_03_test_06.txt")
TWO_SQUARES_C = load_grid("day_03_test_07.txt")
TWO_SQUARES_D = load_grid("day_03_test_08.txt")
FIVE_SQUARES = load_grid("day_03_test_09.txt")
THIRTY_SQUARES = load_grid("day_03_test_10.txt")

GRID_EXAMPLES = [
    (ONE_SQUARE_A, 1),
    (ONE_SQUARE_B, 1),
    (ONE_SQUARE_C, 1),
    (ONE_SQUARE_D, 1),
    (TWO_SQUARES_A, 2),
    (TWO_SQUARES_B, 2),
    (TWO_SQUARES_C, 2),
    (TWO_SQUARES_D, 2),
    (FIVE_SQUARES, 5),
    (THIRTY_SQUARES, 30),
]

FILE_EXAMPLES = [
    ("day_03_test_01.txt", 1),
    ("day_03_test_02.txt", 1),
    ("day_03_test_03.txt", 1),
    ("day_03_test_04.txt", 1),
    ("day_03_test_05.txt", 2),
    ("day_03_test_06.txt", 2),
    ("day_03_test_07.txt", 2),
    ("day_03_test_08.txt", 2),
    ("day_03_test_09.txt", 5),
    ("day_03_test_10.txt", 30),
]


def test_example_grids_are_loaded():
    assert ONE_SQUARE_A.max == Coordinate(4, 4)
    assert ONE_SQUARE_A.locate_values("#") == [
        Coordinate(0, 0),
        Coordinate(4, 0),
        Coordinate(0, 4),
        Coordinate(4, 4),
    ]
    assert TWO_SQUARES_C.max == Coordinate(6, 6)
    assert len(THIRTY_SQUARES.locate_values("#")) == 25


@pytest.mark.parametrize("filename, expected", FILE_EXAMPLES)
def test_part_one_examples(filename, expected):
    assert day03.part_one(example_path(filename)) == expected
