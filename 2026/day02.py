from aocd import get_data, submit


def solve_part1(data):
    track = "roygbv" * len(data)
    distance = 0

    for color in data:
        index = track.find(color, 1)
        track = track[index:]
        distance += index

    return distance


if __name__ == "__main__":
    test = "obbvb"

    assert solve_part1(test) == 16, "Test (pt 1) failed"

    data = get_data(year=2026, day=2)
    solve1 = solve_part1(data)
    submit(solve1, part="a", day=2, year=2026)
