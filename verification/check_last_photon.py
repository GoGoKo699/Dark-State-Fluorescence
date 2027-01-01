"""The test sums exact angular momentum multiplicities, checks the four-atom conditional mean and compares the two formulas for mean extinction time on every active ladder through size 24."""
from fractions import Fraction as F
from math import comb

for s in range(1, 25):
    total = 0
    for h in range(s//2+1):
        A = s-2*h+1
        multiplicity = comb(s,h)-(comb(s,h-1) if h else 0)
        total += A*multiplicity
        assert multiplicity == F(A*comb(s,h), s-h+1)
        for C in range(1,A):
            direct = sum(F(1,i*(A-i)) for i in range(1,C+1))
            separated = sum(F(1,i)+F(1,A-i) for i in range(1,C+1))
            assert direct*A == separated
            if s == 2 and C == 2:
                assert direct == 1 and direct != F(3,2)
    assert total == 2**s
print("OK")
