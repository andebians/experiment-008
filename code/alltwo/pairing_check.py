"""Exact check of the supplement's example of seven anchors in pairing position.

Seven anchors a_1, ..., a_7 (complex numbers) are in pairing position if for some index j (the
pivot) and some partition of the other six indices into three pairs {k, l} the three products
(a_k - a_j)(a_l - a_j) are equal; then h(x) = a_j + c/(x - a_j), with c the common value,
exchanges the two anchors of each pair and a_j with infinity.  For each configuration the
program tests all 7 * 15 = 105 conditions in exact arithmetic over Q(i).  It then compares the
COMPLETE list of the conditions that hold -- pivot, partition and common product -- with the
list claimed in the text: for each of the two configurations exactly one condition, with pivot
a_j = 0, common product c = 1 and the stated pairs, and no condition for the control
configuration.  It also checks that h exchanges the two anchors of each pair and fixes no
anchor, that the seven anchors are distinct, and that they are not collinear.  The program
uses no assert statements, so python3 -O does not skip a check; it exits with status 0 only if
everything is as claimed.

Python standard library only.  Run from the repository root:
    python3 code/alltwo/pairing_check.py
"""
from fractions import Fraction as Fr


def gi(re, im=0):
    return (Fr(re), Fr(im))


def sub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def mul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def div(a, b):
    n = b[0] * b[0] + b[1] * b[1]
    return ((a[0] * b[0] + a[1] * b[1]) / n, (a[1] * b[0] - a[0] * b[1]) / n)


def show(a):
    re, im = a
    if im == 0:
        return str(re)
    if re == 0:
        return f"{im}i"
    return f"{re}{'+' if im > 0 else '-'}{abs(im)}i"


def matchings(idx):
    """All partitions of the list idx (of even length) into pairs."""
    if not idx:
        yield []
        return
    a = idx[0]
    for k in range(1, len(idx)):
        rest = idx[1:k] + idx[k + 1:]
        for m in matchings(rest):
            yield [(a, idx[k])] + m


def collinear(pts):
    p0, p1 = pts[0], pts[1]
    return all((p1[0] - p0[0]) * (q[1] - p0[1]) - (p1[1] - p0[1]) * (q[0] - p0[0]) == 0
               for q in pts)


def fail(msg):
    print("RESULT: NOT AS EXPECTED (" + msg + ")")
    raise SystemExit(1)


def check(name, anchors):
    if not (len(anchors) == 7 and len(set(anchors)) == 7):
        fail("the anchors of " + name + " are not seven distinct points")
    total, hits = 0, []
    for j in range(7):
        others = [k for k in range(7) if k != j]
        for m in matchings(others):
            total += 1
            prods = [mul(sub(anchors[k], anchors[j]), sub(anchors[l], anchors[j]))
                     for k, l in m]
            if prods[0] == prods[1] == prods[2]:
                c = prods[0]
                h = lambda x: add(anchors[j], div(c, sub(x, anchors[j])))
                for k, l in m:
                    if not (h(anchors[k]) == anchors[l] and h(anchors[l]) == anchors[k]):
                        fail("h does not exchange a pair in " + name)
                    if h(anchors[k]) == anchors[k]:
                        fail("h fixes an anchor in " + name)
                hits.append((j, m, c))
    print(f"{name}: anchors {', '.join(show(a) for a in anchors)}")
    print(f"  collinear: {collinear(anchors)};  conditions tested: {total};  conditions that"
          f" hold: {len(hits)}")
    for j, m, c in hits:
        pairs = ", ".join("{" + show(anchors[k]) + ", " + show(anchors[l]) + "}" for k, l in m)
        print(f"    a_j = {show(anchors[j])}, c = {show(c)}, pairs {pairs}")
    return {(anchors[j], frozenset(frozenset((anchors[k], anchors[l])) for k, l in m), c)
            for j, m, c in hits}, total, len(hits)


def claim(anchors):
    """The claimed list: pivot anchors[0] = 0, product 1, pairs (1,2), (3,4), (5,6)."""
    pairs = frozenset(frozenset((anchors[k], anchors[k + 1])) for k in (1, 3, 5))
    return {(gi(0), pairs, gi(1))}


if __name__ == "__main__":
    ex1 = [gi(0), gi(2), gi(Fr(1, 2)), gi(3), gi(Fr(1, 3)), gi(0, 1), gi(0, -1)]
    ex2 = [gi(0), gi(2), gi(Fr(1, 2)), gi(1, 2), gi(Fr(1, 5), Fr(-2, 5)), gi(-1, 3),
           gi(Fr(-1, 10), Fr(-3, 10))]
    control = [gi(0), gi(2), gi(Fr(1, 2)), gi(Fr(22, 7)), gi(Fr(1, 3)), gi(0, 1), gi(0, -1)]
    got1 = check("Example, first configuration", ex1)
    got2 = check("Example, second configuration", ex2)
    got3 = check("Control (first configuration with 3 replaced by 22/7)", control)
    if got1 != (claim(ex1), 105, 1):
        fail("first configuration: the list of conditions differs from the claim")
    if got2 != (claim(ex2), 105, 1):
        fail("second configuration: the list of conditions differs from the claim")
    if got3 != (set(), 105, 0):
        fail("control configuration: some condition holds")
    if collinear(ex1) or collinear(ex2):
        fail("a configuration is collinear")
    print("Verified for both configurations: unique condition, pivot 0, common product 1, and "
          "the stated pairs.")
    print("RESULT: as expected")
