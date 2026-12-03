from scripts.day02 import get_distance, total_distance, part_one
from pathlib import Path
INPUTS = Path(__file__).parent / "inputs"

def test_get_distance():
    sequence = "roygbv"
    assert get_distance("r", "r", sequence) == 6
    assert get_distance("r", "g", sequence) == 3
    assert get_distance("b", "y", sequence) == 4
    assert get_distance("v", "r", sequence) == 1

def test_total_distance():
    assert total_distance(programme="roygbv", sequence="roygbv") == 11
    assert total_distance(programme="vbgyor", sequence="roygbv") == 30
    assert total_distance(programme="vvvvvv", sequence="roygbv") == 35

def test_run_part_one():
    result = part_one(str(INPUTS / "day_02_test.txt"))
    assert result == 11