#!/usr/bin/env python3
"""Exact checker for balanced r-colourings of K_n (Erdos problem #617 family).

A colouring of the edges of K_n with colours 0..r-1 is BALANCED if every set of
r+1 vertices sees all r colours on its internal edges. Equivalently, for every
colour c, the graph G_c of colour-c edges has no independent set of size r+1.

Witness file format (JSON):
  {
    "r": 6,                      # number of colours, integer >= 2
    "n": 36,                     # number of vertices, integer >= 1
    "matrix": [[-1, 0, 3, ...],  # n x n, symmetric, diagonal = -1,
               ...],             # off-diagonal entries are ints in 0..r-1
    "note": "optional free text"  # ignored
  }

Usage:
  python3 checker.py witness.json            # prints VALID ... or INVALID: reason
  python3 checker.py witness.json --brute    # also runs the slow brute-force method
Exit code: 0 for VALID, 1 for INVALID, 2 for a malformed file.

Two independent methods are implemented:
  * fast: for each colour, an exact branch-and-bound search for an independent
    set of size r+1 in G_c (bitmasks, exhaustive, no heuristics).
  * brute: enumerate every (r+1)-subset and every colour (only for small n).
Uses only the Python standard library.
"""
import itertools, json, sys


class Malformed(Exception):
    pass


def load(path):
    try:
        with open(path) as fh:
            d = json.load(fh)
    except Exception as e:  # noqa: BLE001
        raise Malformed("cannot read JSON: %s" % e)
    return parse(d)


def parse(d):
    if not isinstance(d, dict):
        raise Malformed("top level must be a JSON object")
    for k in ("r", "n", "matrix"):
        if k not in d:
            raise Malformed("missing key %r" % k)
    r, n, M = d["r"], d["n"], d["matrix"]
    if type(r) is not int or r < 2:
        raise Malformed("r must be an integer >= 2")
    if type(n) is not int or n < 1:
        raise Malformed("n must be a positive integer")
    if not isinstance(M, list) or len(M) != n:
        raise Malformed("matrix must be a list of n=%d rows" % n)
    for i, row in enumerate(M):
        if not isinstance(row, list) or len(row) != n:
            raise Malformed("row %d must have n=%d entries" % (i, n))
        for j, x in enumerate(row):
            if type(x) is not int:
                raise Malformed("entry (%d,%d) is not an integer" % (i, j))
            if i == j:
                if x != -1:
                    raise Malformed("diagonal entry (%d,%d) must be -1" % (i, i))
            elif not 0 <= x < r:
                raise Malformed("entry (%d,%d)=%d is not a colour in 0..%d" % (i, j, x, r - 1))
    for i in range(n):
        for j in range(i + 1, n):
            if M[i][j] != M[j][i]:
                raise Malformed("matrix not symmetric at (%d,%d)" % (i, j))
    return r, n, M


def find_independent(adj, n, size):
    """Exact search: return SIZE pairwise non-adjacent vertices, or None.
    adj[v] is a bitmask of the neighbours of v."""
    full = (1 << n) - 1
    nonadj = [full & ~adj[v] & ~(1 << v) for v in range(n)]

    def rec(chosen, cand):
        if len(chosen) == size:
            return chosen
        while cand:
            if bin(cand).count("1") < size - len(chosen):
                return None
            v = cand.bit_length() - 1
            cand &= ~(1 << v)
            res = rec(chosen + [v], cand & nonadj[v])
            if res is not None:
                return res
        return None

    return rec([], full)


def check_fast(r, n, M):
    for c in range(r):
        adj = [0] * n
        for i in range(n):
            for j in range(n):
                if i != j and M[i][j] == c:
                    adj[i] |= 1 << j
        S = find_independent(adj, n, r + 1)
        if S is not None:
            return False, (sorted(S), c)
    return True, None


def check_brute(r, n, M):
    allc = (1 << r) - 1
    for S in itertools.combinations(range(n), r + 1):
        seen = 0
        for a, b in itertools.combinations(S, 2):
            seen |= 1 << M[a][b]
            if seen == allc:
                break
        if seen != allc:
            missing = min(c for c in range(r) if not seen >> c & 1)
            return False, (list(S), missing)
    return True, None


def verdict(r, n, M, brute=False):
    ok, info = check_fast(r, n, M)
    if brute:
        ok2, _ = check_brute(r, n, M)
        if ok2 != ok:
            raise RuntimeError("INTERNAL DISAGREEMENT between fast and brute methods")
    if not ok:
        S, c = info
        return False, "INVALID: vertices %s span no edge of colour %d" % (S, c)
    msg = "VALID: balanced %d-colouring of K_%d" % (r, n)
    if n >= r * r + 1 and r >= 3:
        msg += " -- COUNTEREXAMPLE to Erdos #617 at r=%d (n >= r^2+1)" % r
    return True, msg


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    try:
        r, n, M = load(argv[1])
    except Malformed as e:
        print("INVALID: malformed file: %s" % e)
        return 2
    ok, msg = verdict(r, n, M, brute="--brute" in argv)
    print(msg)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
