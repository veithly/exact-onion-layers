"""Exact planar convex-layer decomposition using only Python integer arithmetic."""
from collections.abc import Iterable, Iterator

Point = tuple[int, int]


def _points(points: Iterable[Point]) -> list[Point]:
    normalized = set()
    for point in points:
        x, y = point
        if type(x) is not int or type(y) is not int:
            raise TypeError("coordinates must be Python integers, not floats or bools")
        normalized.add((x, y))
    return sorted(normalized)


def _cross(p: Point, q: Point, r: Point) -> int:
    return (q[0] - p[0]) * (r[1] - q[1]) - (q[1] - p[1]) * (r[0] - q[0])


def _chain(points: Iterable[Point]) -> list[Point]:
    stack: list[Point] = []
    for p in points:
        while len(stack) > 1 and _cross(stack[-2], stack[-1], p) < 0:
            stack.pop()
        stack.append(p)
    return stack


def layers(points: Iterable[Point]) -> Iterator[tuple[Point, ...]]:
    """Yield sorted boundary sets, outside first, removing edges as well as vertices."""
    active = _points(points)
    while active:
        shell = set(_chain(active))
        shell.update(_chain(reversed(active)))
        yield tuple(p for p in active if p in shell)
        active = [p for p in active if p not in shell]


def depth_map(points: Iterable[Point]) -> dict[Point, int]:
    """Return the zero-based removal round of each distinct point."""
    return {p: r for r, layer in enumerate(layers(points)) for p in layer}


def core(points: Iterable[Point], rounds: int) -> tuple[Point, ...]:
    """Return the sorted points surviving a fixed number of complete peels."""
    if type(rounds) is not int:
        raise TypeError("rounds must be an integer")
    if rounds < 0:
        raise ValueError("rounds must be nonnegative")
    active = _points(points)
    for _ in range(rounds):
        if not active:
            break
        shell = set(_chain(active))
        shell.update(_chain(reversed(active)))
        active = [p for p in active if p not in shell]
    return tuple(active)
