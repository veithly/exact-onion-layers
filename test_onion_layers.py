from itertools import combinations, product
import random
import unittest
from onion_layers import core, depth_map, layers


def brute(points):
    """All exposed faces via support lines, independent of chain construction."""
    remaining = set(points)
    while remaining:
        shell = set()
        for p, q in combinations(remaining, 2):
            dx, dy = q[0]-p[0], q[1]-p[1]
            values = [dx*(r[1]-p[1])-dy*(r[0]-p[0]) for r in remaining]
            if min(values) >= 0 or max(values) <= 0:
                shell.update((p, q))
        if len(remaining)==1:
            shell.update(remaining)
        assert shell
        yield tuple(sorted(shell))
        remaining -= shell


class Peeling(unittest.TestCase):
    def test_every_small_grid(self):
        grid = list(product(range(3), repeat=2))
        for mask in range(512):
            sample=[p for i,p in enumerate(grid) if mask>>i&1]
            self.assertEqual(list(layers(sample)),list(brute(sample)))

    def test_random(self):
        rng=random.Random(291)
        for _ in range(200):
            sample=[(rng.randrange(-6,7),rng.randrange(-6,7)) for _ in range(24)]
            expected=list(brute(sample))
            self.assertEqual(list(layers(iter(sample))),expected)
            for r in range(len(expected)+2):
                self.assertEqual(core(sample,r),tuple(sorted(p for s in expected[r:] for p in s)))

    def test_flat(self):
        for points in ([(2,y) for y in range(15)],[(x,x*3+1) for x in range(-10,10)]):
            self.assertEqual(list(layers(points)),[tuple(sorted(points))])

    def test_depth_and_duplicates(self):
        grid=list(product(range(5),repeat=2))
        self.assertEqual(depth_map(grid*2),{(x,y):min(x,y,4-x,4-y) for x,y in grid})

    def test_big(self):
        a=10**160
        points=[(0,0),(a,0),(a,a),(0,a),(a-1,a-1)]
        self.assertEqual(core(points,1),((a-1,a-1),))

    def test_empty(self):
        self.assertEqual(core([],10**6),())
        self.assertEqual(list(layers([])),[])

    def test_bad_input(self):
        with self.assertRaises(TypeError): list(layers([(1,2.0)]))
        with self.assertRaises(TypeError): depth_map([(True,1)])
        with self.assertRaises(ValueError): core([], -1)
        with self.assertRaises(TypeError): core([], False)
