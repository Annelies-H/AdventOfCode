from python_utils.fileparsers import parse_string


def get_distance(current_waypoint: str, target_waypoint: str, sequence: str) -> int:
    if current_waypoint == target_waypoint:
        return len(sequence)
    current_position = sequence.index(current_waypoint)
    target_position = sequence.index(target_waypoint)
    if target_position > current_position:
        return target_position - current_position
    return target_position + len(sequence) - current_position

def total_distance(programme: str, sequence: str) -> int:
    total = 0
    current_waypoint = sequence[0]
    for target in programme:
        total += get_distance(current_waypoint=current_waypoint, target_waypoint=target, sequence=sequence)
        current_waypoint = target
    return total

def part_one(filepath="./inputs/day02.txt") -> int:
    sequence = "roygbv"
    programme = parse_string(filepath)
    return total_distance(sequence=sequence, programme=programme)