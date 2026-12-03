"""Exact checks for the four-piece dissection and its thin-triangle lower bound."""

from fractions import Fraction as F
from itertools import combinations


def p(x, v):
    """Store normalized coordinates (u,v), with physical coordinates (10u,v)."""
    return F(x), F(v)


X_SCALE = F(10)
O, A, B = p(0, 0), p(1, 0), p(0, 1)
L, M, N, C = p(0, "1/3"), p(0, "1/2"), p(0, "2/3"), p("1/2", "1/2")
SOURCE = (O, A, B)
TARGET = (O, p(2, -1), p(3, -1))
SOURCE_PIECES = ((A, M, L), (M, A, C, N), (B, N, C), (O, A, L))
# Each move is (sign, dx, dv), taking z to sign*z + (dx,dv).
MOVES = ((-1, 1, 0), (1, 1, -1), (-1, 2, 0), (1, 2, -1))


def check(condition, message):
    if not condition:
        raise ValueError(message)


def transform(polygon, move):
    sign, dx, dv = move
    return tuple((sign * x + dx, sign * v + dv) for x, v in polygon)


TARGET_PIECES = tuple(transform(poly, move) for poly, move in zip(SOURCE_PIECES, MOVES))


def edges(polygon):
    return zip(polygon, polygon[1:] + polygon[:1])


def cross(a, b, c):
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def orient_convex(polygon):
    turns = [cross(a, b, v) for a, b in edges(polygon) for v in polygon if v not in (a, b)]
    check(turns and len(set(polygon)) == len(polygon), "degenerate polygon")
    if all(value < 0 for value in turns):
        return polygon[::-1]
    check(all(value > 0 for value in turns), "polygon is not strictly convex")
    return polygon


def physical_area(polygon):
    double_area = sum(x * t - v * s for (x, v), (s, t) in edges(polygon))
    return X_SCALE * abs(double_area) / 2


def distance_squared(a, b):
    return (X_SCALE * (a[0] - b[0])) ** 2 + (a[1] - b[1]) ** 2


def clip(polygon, a, b):
    """Intersect a convex polygon with the closed half-plane left of a -> b."""
    result = []
    for p1, p2 in edges(polygon):
        first, last = cross(a, b, p1), cross(a, b, p2)
        if first >= 0:
            result.append(p1)
        if first * last < 0:
            t = first / (first - last)
            result.append(tuple(x + t * (y - x) for x, y in zip(p1, p2)))
    return result


def verify_tiling(board, pieces):
    board = orient_convex(board)
    shapes = [orient_convex(piece) for piece in pieces]
    for piece in shapes:
        check(all(cross(a, b, v) >= 0 for a, b in edges(board) for v in piece),
              "piece extends beyond the board")
    for first, second in combinations(shapes, 2):
        intersection = first
        for a, b in edges(second):
            intersection = clip(intersection, a, b)
        check(physical_area(intersection) == 0, "two pieces overlap in positive area")
    areas = tuple(map(physical_area, pieces))
    check(sum(areas) == physical_area(board) == 5, "area mismatch")
    return areas


def verify_upper_bound():
    source_areas = verify_tiling(SOURCE, SOURCE_PIECES)
    target_areas = verify_tiling(TARGET, TARGET_PIECES)
    check(source_areas == target_areas, "movement changed piece areas")
    for original, moved in zip(SOURCE_PIECES, TARGET_PIECES, strict=True):
        for i, j in combinations(range(len(original)), 2):
            check(distance_squared(original[i], original[j]) == distance_squared(moved[i], moved[j]),
                  "movement changed the distance between two vertices")
    print("Both tilings: four pieces match in pairs, with disjoint interiors and physical area 5.")
    print("Individual physical areas:", ", ".join(map(str, source_areas)))


def strip(polygon, left, right):
    """Clip to an interval of physical horizontal coordinates."""
    left, right = left / X_SCALE, right / X_SCALE
    polygon = clip(polygon, p(left, 1), p(left, 0))
    return clip(polygon, p(right, 0), p(right, 1))


def verify_lower_bound():
    a, b = F("10.1"), F("19.9")
    diameter_sq = max(distance_squared(u, v) for u, v in combinations(SOURCE, 2))
    check(diameter_sq == 101 < a ** 2 and 30 - b == a,
          "an endpoint piece could reach the central band")
    gap, span = b - a, F("9.7")
    check(gap == F("9.8") and gap ** 2 - 1 > span ** 2,
          "insufficient separation of the source preimages")
    width, radius = F(1), F("1.5")
    check(width ** 2 + 1 < radius ** 2, "slab radius estimate fails")
    cap_start = span - radius
    check(cap_start == F("8.2"), "unexpected location of the source cap")
    cap_area = physical_area(strip(SOURCE, cap_start, 10))
    check(cap_area == F(81, 500) < F(1, 6),
          "source cap is large enough for a slab")
    for lo, hi in ((a, a + width), (b - width, b)):
        check(10 < a <= lo < hi <= b < 20 and hi - lo == width, "slab outside the central band")
        # On [10,20] the physical upper and lower edges are y=-x/30 and y=-x/20.
        actual_area = physical_area(strip(TARGET, lo, hi))
        check(actual_area == (hi ** 2 - lo ** 2) / 120 > F(1, 6),
              "target slab has insufficient area")
    print(f"Lower bound: D² = {diameter_sq} < ({a})², preimage horizontal span > {span}.")
    print(f"Each candidate slab has area > 1/6, exceeding cap area {cap_area}.")


if __name__ == "__main__":
    verify_upper_bound()
    verify_lower_bound()
