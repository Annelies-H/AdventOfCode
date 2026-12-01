

from pathlib import Path

from scripts.day01 import part_one

INPUTS = Path(__file__).parent / "inputs"


def test_run_part_one():
    result = part_one(str(INPUTS / "day_01_test.txt"))
    assert result == 186276




