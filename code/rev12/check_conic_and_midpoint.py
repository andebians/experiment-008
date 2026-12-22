#!/usr/bin/env python3
"""Exact checks for the two arithmetic theorems on irrational squared anchor distances.

  [1] Conic theorem (test of the formulas on examples; the proof is in the paper).  For random
      anchors 0, p_1, p_2 with coordinates in Q(sqrt 2), p_1, p_2 linearly independent and
      |p_1|^2 irrational: with G = U^T U, U = (p_1 p_2), g = diag G and H = G^{-1},
        (a) some entry of H is irrational;
        (b) 4 |P|^2 = (v+g)^T H (v+g) for v_j = 2 p_j.P - |p_j|^2, for random points P;
        (c) the polynomial in v obtained by applying the coefficient of sqrt 2 to
            (v+g)^T H (v+g) has rational coefficients and a non-zero quadratic part.
  [2] Three anchors of the sharpness example: with e = sqrt T, T = (sqrt 6 + sqrt 2)/2, the
      images Q1, Q0, Q2 of i e, -e, -i e under z -> 1/(z - e) are as displayed in the paper, Q0 is
      the midpoint of Q1 and Q2, 2 |Q1 - Q0|^2 = 1/(2T) is irrational, and
      |P-Q1|^2 + |P-Q2|^2 - 2 |P-Q0|^2 = 1/(2T) for random P (this is a polynomial identity).
  [3] Similar copies: the squared distances |Q1-Q0|^2 = 1/(4T) and |X-Q0|^2 = T/4, where X is the
      image of exp(pi i/4)/e, have the irrational quotient T^2 = 2 + sqrt 3.
  [4] Remark 4.4 (added for revision 13): x -> 1 + 2 e x sends the seven anchors to 0, i, -i and
      -c +- i c for c = (sqrt 3 +- 1)/2, and the identities used in the remark hold.

Python standard library only; no assert statements; exit status 0 only if everything holds.
Run from the repository root:  python3 code/rev12/check_conic_and_midpoint.py
"""
import os
import random
import sys
from fractions import Fraction as Fr

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "rev10"))
from nf import El, E, J  # noqa: E402

BAD = 0


def check(ok, msg):
    global BAD
    print(("  ok    " if ok else "  FAIL  ") + msg)
    BAD += (not ok)


class S:
    """a + b sqrt 2"""
    def __init__(self, a, b=0):
        self.a, self.b = Fr(a), Fr(b)

    @staticmethod
    def of(x):
        return x if isinstance(x, S) else S(x)

    def __add__(self, o):
        o = S.of(o)
        return S(self.a + o.a, self.b + o.b)
    __radd__ = __add__

    def __neg__(self):
        return S(-self.a, -self.b)

    def __sub__(self, o):
        return self + (-S.of(o))

    def __mul__(self, o):
        o = S.of(o)
        return S(self.a * o.a + 2 * self.b * o.b, self.a * o.b + self.b * o.a)
    __rmul__ = __mul__

    def inv(self):
        n = self.a * self.a - 2 * self.b * self.b
        return S(self.a / n, -self.b / n)

    def __eq__(self, o):
        o = S.of(o)
        return self.a == o.a and self.b == o.b


def part1():
    print("[1] conic theorem, 500 random triples with coordinates in Q(sqrt 2)")
    rng = random.Random(12)
    q = lambda: Fr(rng.randint(-6, 6), rng.randint(1, 4))
    el = lambda: S(q(), q())
    dot = lambda x, y: x[0] * y[0] + x[1] * y[1]
    n = 0
    irr = ident = quad = True
    while n < 500:
        p = [(el(), el()), (el(), el())]
        det = p[0][0] * p[1][1] - p[0][1] * p[1][0]
        G = [[dot(p[i], p[j]) for j in (0, 1)] for i in (0, 1)]
        if det == 0 or G[0][0].b == 0:
            continue
        n += 1
        d = (G[0][0] * G[1][1] - G[0][1] * G[0][1]).inv()
        H = [[G[1][1] * d, -G[0][1] * d], [-G[0][1] * d, G[0][0] * d]]
        g = [G[0][0], G[1][1]]
        irr &= any(H[i][j].b != 0 for i in (0, 1) for j in (0, 1))
        P = (el(), el())
        v = [2 * dot(p[j], P) - g[j] for j in (0, 1)]
        form = lambda v: sum((H[i][j] * (v[i] + g[i]) * (v[j] + g[j])
                              for i in (0, 1) for j in (0, 1)), S(0))
        ident &= (4 * dot(P, P) == form(v))
        # polynomial F(v) = coefficient of sqrt 2 in form(v), v rational: degree two
        F = lambda x, y: form([S(x), S(y)]).b
        c20 = (F(1, 0) + F(-1, 0) - 2 * F(0, 0)) / 2
        c02 = (F(0, 1) + F(0, -1) - 2 * F(0, 0)) / 2
        c11 = F(1, 1) - F(1, 0) - F(0, 1) + F(0, 0)
        quad &= ((c20, c11, c02) == (H[0][0].b, 2 * H[0][1].b, H[1][1].b)
                 and (c20, c11, c02) != (0, 0, 0))
    check(irr, "(a) H has an irrational entry in all %d cases" % n)
    check(ident, "(b) 4 |P|^2 = (v+g)^T H (v+g) in all %d cases" % n)
    check(quad, "(c) the quadratic part is non-zero in all %d cases" % n)


def part23():
    print("[2] the three anchors Q1, Q0, Q2, exact arithmetic in Q(e, i), e^8 - 4 e^4 + 1 = 0")
    T = E * E
    im = lambda x: (x - E).inv()
    Q1, Q0, Q2 = im(J * E), im(-E), im(-(J * E))
    h = (2 * E).inv()
    check(Q1 == (El([-1]) - J) * h and Q0 == -h and Q2 == (El([-1]) + J) * h,
          "Q1 = (-1-i)/(2e), Q0 = -1/(2e), Q2 = (-1+i)/(2e)")
    check(Q1 + Q2 == 2 * Q0 and not (Q1 == Q2), "Q0 is the midpoint of Q1 and Q2")
    sq = lambda x: x * x.conj()
    c = 2 * sq(Q1 - Q0)
    check(c == (2 * T).inv() and not c.is_rational(), "2 |Q1-Q0|^2 = 1/(2T), irrational")
    rng = random.Random(3)
    ok = True
    for _ in range(50):
        P = El([rng.randint(-5, 5) for _ in range(8)], [rng.randint(-5, 5) for _ in range(8)])
        ok &= sq(P - Q1) + sq(P - Q2) - 2 * sq(P - Q0) == c
    check(ok, "|P-Q1|^2 + |P-Q2|^2 - 2|P-Q0|^2 = 1/(2T) for 50 random P")
    print("[3] similar copies of the seven anchors")
    s2 = T - T.inv()
    z8 = (1 + J) * s2.inv()
    X = im(z8 * E.inv())
    check(s2 * s2 == 2 and z8 * z8 == J, "sqrt 2 = T - 1/T, exp(pi i/4) = (1+i)/sqrt 2")
    check(sq(Q1 - Q0) == (4 * T).inv() and sq(X - Q0) == T * Fr(1, 4),
          "|Q1-Q0|^2 = 1/(4T), |X-Q0|^2 = T/4")
    quo = sq(X - Q0) * sq(Q1 - Q0).inv()
    check(quo == T * T and not quo.is_rational() and (quo - 2) * (quo - 2) == 3,
          "the quotient is T^2 = 2 + sqrt 3, irrational")
    print("[4] normalised anchors and the identities of Remark 4.4")
    norm = lambda a: El([1]) + 2 * E * a
    r3 = T * T - 2
    half = Fr(1, 2)
    cp, cm = (r3 + 1) * half, (r3 - 1) * half
    check(r3 * r3 == 3 and s2 * T == r3 + 1, "sqrt 3 = T^2 - 2, sqrt 2 T = 1 + sqrt 3")
    check(norm(Q0) == El([0]) and norm(Q1) == -J and norm(Q2) == J, "Q0, Q1, Q2 -> 0, -i, i")
    roots = [z8, z8 * J, -z8, -(z8 * J)]
    U4 = El([-1]) * (T.inv() * T.inv())
    check(all((z * E.inv()) * (z * E.inv()) * (z * E.inv()) * (z * E.inv()) == U4 for z in roots),
          "the four numbers zeta/e have fourth power -1/T^2")
    img = [norm(im(z * E.inv())) for z in roots]
    want = [-cp - J * cp, -cp + J * cp, -cm - J * cm, -cm + J * cm]
    check(all(any(a == b for b in want) for a in img) and all(any(a == b for a in img) for b in want),
          "the other four anchors -> -c + i c, -c - i c, c = (sqrt 3 + 1)/2, (sqrt 3 - 1)/2")
    ok = True
    for _ in range(50):
        x, y = El([Fr(rng.randint(-9, 9), 4)]), El([Fr(rng.randint(-9, 9), 5)])
        p = x + J * y
        ok &= sq(p + J) - sq(p - J) == 4 * y
        for c in (cp, cm):
            ok &= sq(p + c + J * c) - sq(p + c - J * c) == 4 * c * y
            ok &= sq(x + c + J * c) == x * x + 2 * c * x + 2 * c * c
    check(ok, "the difference identities, for 50 random points")
    check(2 * cp * cp == r3 + 2 and 2 * cm * cm == 2 - r3, "2 c^2 = 2 + sqrt 3, 2 - sqrt 3")
    x = -r3
    check(sq(x) == 3 and sq(x - J) == 4, "at x = -sqrt 3: |x|^2 = 3, |x - i|^2 = 4")


part1()
part23()
print("RESULT:", "all checks passed" if BAD == 0 else "%d FAILED" % BAD)
sys.exit(1 if BAD else 0)
