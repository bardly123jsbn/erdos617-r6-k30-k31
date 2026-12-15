#!/usr/bin/env python3
"""Tests for checker.py on cases with known answers. Run: python3 test_checker.py"""
import itertools, json, os, random, subprocess, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import checker

HERE = os.path.dirname(os.path.abspath(__file__))
random.seed(617)

def gf(q):
    if q in (2, 3, 5):
        return (lambda a, b: (a + b) % q), (lambda a, b: (a * b) % q)
    if q == 4:  # GF(4) = F2[x]/(x^2+x+1), elements as 2-bit ints
        def mul(a, b):
            p = 0
            for i in range(2):
                if b >> i & 1:
                    p ^= a << i
            if p & 4:
                p ^= 0b111
            return p
        return (lambda a, b: a ^ b), mul
    raise ValueError(q)

def affine_colouring(q):
    """Balanced q-colouring of K_{q^2}: points of AG(2,q); colour of a pair = direction
    of the line through them, with directions q and q-1 merged into colour q-1."""
    add, mul = gf(q)
    pts = [(x, y) for x in range(q) for y in range(q)]
    neg = {a: [b for b in range(q) if add(a, b) == 0][0] for a in range(q)}
    inv = {a: [b for b in range(q) if mul(a, b) == 1][0] for a in range(1, q)}
    n = q * q
    M = [[-1] * n for _ in range(n)]
    for i, j in itertools.combinations(range(n), 2):
        (x1, y1), (x2, y2) = pts[i], pts[j]
        dx, dy = add(x2, neg[x1]), add(y2, neg[y1])
        d = q if dx == 0 else mul(dy, inv[dx])
        M[i][j] = M[j][i] = min(d, q - 1)
    return M

def pentagon():
    M = [[-1] * 5 for _ in range(5)]
    for i, j in itertools.combinations(range(5), 2):
        M[i][j] = M[j][i] = 0 if (j - i) % 5 in (1, 4) else 1
    return M

def random_colouring(n, r):
    M = [[-1] * n for _ in range(n)]
    for i, j in itertools.combinations(range(n), 2):
        M[i][j] = M[j][i] = random.randrange(r)
    return M

def extend(M, r):
    n = len(M)
    N = [row + [random.randrange(r)] for row in M]
    N.append([N[i][n] for i in range(n)] + [-1])
    return N

def run_cli(obj, raw=None, brute=True):
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as fh:
        fh.write(raw if raw is not None else json.dumps(obj))
        p = fh.name
    args = [sys.executable, os.path.join(HERE, "checker.py"), p] + (["--brute"] if brute else [])
    out = subprocess.run(args, capture_output=True, text=True)
    os.unlink(p)
    return out.returncode, out.stdout.strip()

cases = []
P = pentagon()
cases.append(("r=2 K_5 pentagon (known balanced)", {"r": 2, "n": 5, "matrix": P}, None, 0))
for q in (3, 4, 5):
    A = affine_colouring(q)
    cases.append(("r=%d K_%d affine plane (known balanced)" % (q, q * q), {"r": q, "n": q * q, "matrix": A}, None, 0))
    B = [row[:] for row in A]
    S = random.sample(range(q * q), q + 1)  # sabotage: wipe colour 0 from a random (r+1)-set
    for a, b in itertools.combinations(S, 2):
        if B[a][b] == 0:
            B[a][b] = B[b][a] = 1
    cases.append(("r=%d K_%d affine, colour 0 wiped from a %d-set" % (q, q * q, q + 1), {"r": q, "n": q * q, "matrix": B}, None, 1))
    for t in range(3):
        cases.append(("r=%d K_%d affine + random 26th-style vertex #%d" % (q, q*q+1, t),
                      {"r": q, "n": q * q + 1, "matrix": extend(A, q)}, None, 1))
for t in range(3):
    cases.append(("r=2 K_6 random #%d (impossible, R(3,3)=6)" % t, {"r": 2, "n": 6, "matrix": random_colouring(6, 2)}, None, 1))
    cases.append(("r=3 K_10 random #%d (impossible, r=3 theorem)" % t, {"r": 3, "n": 10, "matrix": random_colouring(10, 3)}, None, 1))
bad = [row[:] for row in P]; bad[0][2] = 1 - bad[0][2]
cases.append(("asymmetric matrix", {"r": 2, "n": 5, "matrix": bad}, None, 2))
bad = [row[:] for row in P]; bad[1][3] = bad[3][1] = 2
cases.append(("colour out of range", {"r": 2, "n": 5, "matrix": bad}, None, 2))
bad = [row[:] for row in P]; bad[2][2] = 0
cases.append(("diagonal not -1", {"r": 2, "n": 5, "matrix": bad}, None, 2))
cases.append(("n does not match matrix", {"r": 2, "n": 6, "matrix": P}, None, 2))
cases.append(("missing key r", {"n": 5, "matrix": P}, None, 2))
cases.append(("float entries", {"r": 2, "n": 5, "matrix": [[float(x) for x in row] for row in P]}, None, 2))
cases.append(("not JSON", None, "{this is not json", 2))

fails = 0
for name, obj, raw, want in cases:
    code, out = run_cli(obj, raw)
    ok = code == want
    fails += not ok
    print("%s  %-50s exit=%d  %s" % ("PASS" if ok else "FAIL", name, code, out[:80]))

agree = 0
for t in range(300):
    r = random.choice([2, 3])
    n = random.randint(r + 1, 9)
    M = random_colouring(n, r)
    if checker.check_fast(r, n, M)[0] == checker.check_brute(r, n, M)[0]:
        agree += 1
print("fast/brute agreement on 300 random small colourings: %d/300" % agree)
fails += agree != 300

os.makedirs(os.path.join(HERE, "examples"), exist_ok=True)
for q in (3, 4, 5):
    json.dump({"r": q, "n": q * q, "matrix": affine_colouring(q), "note": "affine plane AG(2,%d), two directions merged" % q},
              open(os.path.join(HERE, "examples", "affine_r%d_n%d.json" % (q, q * q)), "w"))
json.dump({"r": 2, "n": 5, "matrix": P, "note": "pentagon"}, open(os.path.join(HERE, "examples", "pentagon_r2_n5.json"), "w"))
print("ALL PASS" if fails == 0 else "%d FAILURES" % fails)
sys.exit(1 if fails else 0)
