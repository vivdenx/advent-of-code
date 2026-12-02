from aocd import get_data, submit


def travel_distance(data):
    track = "roygbv" * len(data)
    distance = 0

    for color in data:
        index = track.find(color, 1)
        track = track[index:]
        distance += index

    return distance


def solve_part1(data):
    return travel_distance(data)


def solve_part2(data):
    order = "rvbgyo"
    data = "".join(sorted(data, key=order.index))
    return travel_distance(data)


if __name__ == "__main__":
    assert solve_part1("obbvb") == 16, "Test (pt 1) failed"
    assert solve_part1("roygbv") == 11, "Test (pt 1) failed"
    assert solve_part1("vbgyor") == 30, "Test (pt 1) failed"
    assert solve_part1("vvvvvv") == 35, "Test (pt 1) failed"
    assert solve_part2("rybryb") == 32, "Test (pt 2) failed"
    assert solve_part2("vrvbvg") == 33, "Test (pt 2) failed"
    assert solve_part2("groovyyoyo") == 55, "Test (pt 2) failed"
    assert solve_part2("roygbvroygbvroygbv") == 103, "Test (pt 2) failed"

    data = get_data(year=2026, day=2)
    solve1 = solve_part1(data)
    solve2 = solve_part2(data)
    submit(solve1, part="a", day=2, year=2026)
    submit(solve2, part="b", day=2, year=2026)