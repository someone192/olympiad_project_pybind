"""Exhaustive five-box reference used by the engineering portfolio."""
from itertools import combinations, permutations
from math import hypot, isclose

MASS = (8, 6, 5, 4, 2)
CELLS = range(9)
PITCH_MM = 100


def offset(positions):
    # Cell indices are row-major. The middle cell is the origin.
    x = sum(m * (i % 3 - 1) for m, i in zip(MASS, positions))
    y = sum(m * (i // 3 - 1) for m, i in zip(MASS, positions))
    return PITCH_MM * hypot(x, y) / sum(MASS[:len(positions)])


def local_search():
    positions = ()
    for _ in MASS:
        positions = min((positions + (i,) for i in CELLS if i not in positions), key=offset)
    while True:
        candidates = [positions]
        for a, b in combinations(CELLS, 2):
            candidates.append(tuple(b if i == a else a if i == b else i for i in positions))
        best = min(candidates, key=offset)
        if best == positions:
            return positions
        positions = best


if __name__ == '__main__':
    initial = (0, 1, 2, 3, 6)
    greedy = local_search()
    exact = min(permutations(CELLS, len(MASS)), key=offset)
    for name, result, expected in [('Initial', initial, 76.94), ('Local', greedy, 8.94), ('Exact', exact, 0)]:
        assert len(set(result)) == len(MASS)
        assert isclose(offset(result), expected, abs_tol=0.005)
        print(f'{name:8} {offset(result):6.2f} mm  {result}')
