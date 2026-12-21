#!/usr/bin/env python3
from fractions import Fraction
import random, sys
rng = random.Random(20069)
for _ in range(5000):
    a = Fraction(rng.randint(1, 50), 100)
    r2 = Fraction(rng.randint(1, 40), 100)
    r1 = r2 + Fraction(rng.randint(1, 40), 100)
    assert r1 / (a + r1) - r2 / (a + r2) == a * (r1 - r2) / ((a + r1) * (a + r2)) > 0
    e, af, ff, sf = [Fraction(rng.randint(10, 95), 100) for _ in range(4)]
    assert e * af * ff * sf < e
    aa, bb, B = Fraction(rng.randint(1, 30)), Fraction(rng.randint(1, 30)), Fraction(rng.randint(20, 200))
    xB = B * Fraction(rng.randint(1, 99), 100); xP = B - xB
    assert (aa * aa / xB + bb * bb / xP) - (aa + bb) ** 2 / B == (aa * xP - bb * xB) ** 2 / (B * xB * xP) >= 0
assert Fraction(3, 5) * Fraction(1, 2) > Fraction(1, 10) * Fraction(4, 5)
print("[PASS] All 4 HLTH-20069 theorems verified (EXIT 0).")
sys.exit(0)
