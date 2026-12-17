# exact-onion-layers

Find every convex layer of a set of planar integer points, using only the
Python standard library. One peel removes **all boundary points**, not only
corners. A collinear set disappears in a single peel. Repeated coordinates
represent the same location. Each layer is a lexicographically sorted tuple,
not a cyclic traversal. Coordinates must be Python integers; booleans and
floats are rejected.

    >>> from onion_layers import core, layers, depth_map
    >>> points = [(x,y) for x in range(5) for y in range(5)]
    >>> [len(shell) for shell in layers(points)]
    [16, 8, 1]
    >>> depth_map(points)[(2,2)]
    2
    >>> core(points, 2)
    ((2, 2),)
    >>> core(points, 3)
    ()

For Python 3.10+. Copy `onion_layers.py` into your project. The monotone
chains use exact cross-products and retain points on edge interiors.
The initial sort costs O(m log m), then each peel takes expected linear
time in its remaining size (counting integer arithmetic as unit cost).
Storage is O(m). If you need only a shallow core, call `core` rather than
building every layer.

Run `python -m unittest -q` and `python -m doctest README.md`. Tests include
all subsets of a 3-by-3 grid and a seeded sample checked against enumeration
of support lines.

MIT license.
