from black.trans import defaultdict

from python_utils.fileparsers import parse_int_list



def part_one(filepath="./inputs/day01.txt") -> int:
    ids = parse_int_list(filepath)
    counts = defaultdict(int)
    for id in ids:
        counts[id] += 1
    pairs = []
    for pair in counts.items():
        pairs.append((pair[1], pair[0]))
    pairs.sort()
    largest_three = (pairs[-3:])
    result = 1
    for pair in largest_three:
        result *= pair[1]
    return result

def part_two(filepath="./inputs/day01.txt") -> int:
    ids = parse_int_list(filepath)
    counts = defaultdict(int)
    for id in ids:
        counts[id] += 1
    pairs = []
    for pair in counts.items():
        pairs.append((pair[1], pair[0]))
    pairs.sort()
    largest_three = (pairs[:3])
    result = 1
    for pair in largest_three:
        result *= pair[1]
    return result

