"""remark_check.py -- reproduce Remark 2.4 of arXiv:1208.2683 with sympy:
first five primes with least positive primitive root 24, first two primes with largest negative primitive root -12."""
from sympy import primerange, primitive_root, is_primitive_root
pos, neg = [], []
for p in primerange(3, 1100000):
    if len(pos) < 5 and primitive_root(p) == 24: pos.append(p)
    if len(neg) < 2:
        b = 1
        while not is_primitive_root(p - b, p): b += 1
        if b == 12: neg.append(p)
print("least positive primitive root 24:", pos)
print("largest negative primitive root -12:", neg)
