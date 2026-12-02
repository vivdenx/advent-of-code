from collections import Counter
from math import prod

from aocd import get_data, submit


def solve_part1(data):
    return prod(int(id_) for id_, _ in Counter(data).most_common(3))


def solve_part2(data):
    return prod(int(id_) for id_, _ in Counter(data).most_common()[:-4:-1])


if __name__ == "__main__":
    test = """57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76""".splitlines()

    assert solve_part1(test) == 186276, "Test (pt 1) failed"
    assert solve_part2(test) == 193050, "Test (pt 2) failed"

    data = get_data(year=2026, day=1).splitlines()
    solve1 = solve_part1(data)
    solve2 = solve_part2(data)

    submit(solve1, part="a", day=1, year=2026)
    submit(solve2, part="b", day=1, year=2026)
