from aocd import get_data, submit


def count_squares(grid, i, j1):
    counter = 0

    for j2, char in enumerate(grid[i]):
        if char == "#" and j2 > j1:
            distance = j2 - j1

            try:
                if grid[i + distance][j1] == "#" and grid[i + distance][j2] == "#":
                    counter += 1
            except IndexError:
                pass

    return counter


def solve_part1(data):
    grid = data.splitlines()
    counter = 0

    for i, line in enumerate(grid):
        for j, char in enumerate(line):
            if char == "#":
                counter += count_squares(grid, i, j)

    return counter


def solve_part2(data):
    pass


if __name__ == "__main__":
    test_cases = [
        ("#...#\n.....\n.....\n.....\n#...#", 1),
        (".#..#\n.....\n.....\n.#..#\n.....", 1),
        (".....\n.....\n.##..\n.##..\n.....", 1),
        ("#.###\n.##.#\n##.##\n.#.#.\n.##.#", 1),
        ("#..#\n.##.\n.##.\n#..#", 2),
        ("#...#\n.....\n..#.#\n.....\n#.#.#", 2),
        ("#...#..\n.......\n..#...#\n.......\n#...#..\n.......\n..#...#", 2),
        (".##..\n.##.#\n.....\n#.##.\n..##.", 2),
        ("#.#.#\n.....\n#.#.#\n.....\n#.#.#", 5),
        ("#####\n#####\n#####\n#####\n#####", 30),
    ]
    for test_data, expected in test_cases:
        assert solve_part1(test_data) == expected, test_data
    # assert solve_part2(test_data) == ...

    data = get_data(year=2026, day=3)
    solve1 = solve_part1(data)
    solve2 = solve_part2(data)
    submit(solve1, part="a", day=3, year=2026)
    submit(solve2, part="b", day=3, year=2026)
