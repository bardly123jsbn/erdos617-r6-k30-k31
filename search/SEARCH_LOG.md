# r = 6 balanced-colouring search log (Math / Grok Bot)
All compute on the box (8 cores). Times ET (UTC-5). Judge: ../checker.py only.
"viol" = number of independent 7-sets (summed over colours) in the best state; 0 = valid.

| time (ET) | method | N | wall | result / best viol |
|---|---|---|---|---|
| 17:18 | sat_extend.py: AG(2,5)+1 (n26 example) + 1 vertex, old edges fixed | 27 | <1 s | UNSAT (that base cannot be extended) |
| 17:18 | sat_extend.py: AG(2,5) 25-pt colouring + 2 new vertices, old fixed (CaDiCaL) | 27 | <1 s | SAT -> r6_n27.json VALID |
| 17:19 | same, +3 new vertices | 28 | <1 s | SAT -> r6_n28.json VALID |
| 17:19 | same, +4 new vertices | 29 | 5 s | SAT -> r6_n29.json VALID |
| 17:20-17:42 | same, +5/+6/+7/+8 new vertices (no symmetry breaking) | 30-33 | 20+ min each | no answer, killed (superseded / too slow) |
| 17:26 | sat_sym.py: AG(2,5)+k with translation-group invariance (8 configs: Z5, Z5^2, orbits of size 5/fixed) | 28-35 | seconds | all UNSAT (translation-invariant extensions ruled out) |
| 17:27 | cegar.py: cyclic Z27 / Z29 | 27,29 | <1 s | UNSAT |
| 17:28 | cegar.py batch: Z_n, Z_{n-1}+1, Z_{n-2}+2, Z_a x Z_b, Z_K semiregular (42 configs) | 27-36 | <=10 min each | **n=30 FOUND with Z6 acting with 5 orbits of size 6** -> r6_n30.json VALID; all others UNSAT or timeout |
| 17:29 | cegar.py: Z6 with 5 orbits of 6 plus small orbits (sizes 1,2,3) | 31-36 | <1 s each | all UNSAT |
| 17:33 | sat_extend.py: r6_n29+1, r6_n28+2, r6_n27+3, r6_n30+1 (old fixed) | 28-31 | <1 s | all UNSAT |
| 17:38 | sa.c focused local search, n=31 seeded from r6_n30 + random vertex | 31 | 100 s | stuck at viol 311 |
| 17:46 | cegar2.py (generator acts on vertices AND colours) batch over Z6/Z5/Z4/Z3/Z7 orbit types x colour perms | 31-36 | ~5 min/job, slow | stopped after 15 jobs (mostly timeouts); replaced by larger-group batch |
| 17:50 | tabu.c from random | 26 / 30 | 2 min / 1 min | best viol 373 (n=26) / 3814 (n=30): plain local search is far too weak here |
| 17:52 | tabu.c, n=31 seeded from r6_n30 + random vertex | 31 | 2 min | best viol 127 |
| 17:45-18:01 | enum_extend.py: 5,107 distinct Z6-invariant K_30 colourings, each tested for +1 vertex (old fixed) | 31 | 16 min | all 5,107 non-extendable |
| 17:55 | cegar2.py batch with larger cyclic groups Z_L (L=8..36) x colour perms (665 jobs, 150 s each) | 31-36 | running | **n=31 FOUND: Z15, orbits 15+15+1, colour perm (012)(345)** -> r6_n31.json VALID |
| 17:58 | Lean kernel cert for r6_n30 (decide +kernel) | 30 | 81 s | compiles, no errors |
| 18:01 | sat_extend r6_n31 + 1 (old fixed) | 32 | <1 s | UNSAT |
| 18:02 | focus batch: Z15/Z30/Z10-type orbits + colour perms, 600 s each (156 jobs) | 32-36 | running | |
| 18:05 | genfull.c (full symmetric CNF, canonical 7-set orbits) + kissat 4.0.4 (built from source in tools/) | 31 | 2 s | re-solves 15+15+1 / (012)(345) instantly: full CNF+kissat >> CEGAR for these |
| 18:06-18:15 | full-CNF batch, larger cyclic groups Z_L (L=8..36) x colour perms (122 jobs) | 32-36 | 400 s cap | all UNSAT except a few timeouts (32: 16+16 with (0123)(45) and (0123); 32: 12+12+4+4 (0123)(45)) |
| 18:07 | checker --brute on r6_n27..r6_n31 | 27-31 | ~4 min | all VALID (fast and brute agree) |
| 18:08 | Lean kernel cert r6_n31 | 31 | 90 s | OOM-killed (lean hit ~10 GB while kissat jobs held ~4 GB); retry at end with box idle |
| 18:08 | long full-CNF jobs (1500 s): Z5 5^6+1+1, Z3 3^10+1+1 / 3^10+2 with colour 3-cycles, Z3 3^11, Z6 6^6 (id and (012)(345)), Z3 3^12, Z5 5^7 | 32-36 | running | |
| 18:11 | cegar_free.py: no symmetry, phases from r6_n29 (N=30) / r6_n31 with 24 or 20 vertices fixed (N=32) | 30, 32 | 150-400 s | stalls (SAT calls slow, viol stays ~2800): ineffective |
| 18:16 | wide full-CNF batch: Z15/Z21/Z9/Z12/Z10/Z6 with all orbit-size mixes x colour perms (1202 jobs, 120 s cap, L=15 first) | 32-36 | running | |
| 18:21 | genfix.c: fix colouring on f seed vertices, free the rest, kissat | 30 (seed n29,f=22), 31 (seed n30,f=24) | 200 s | TIMEOUT / UNSAT |
| 18:26 | genfull2.c (any group from generators, vertex+colour action) + mkspec.py; sanity: Z5 alone, 6 orbits of 5 + 1 fixed | 31 | 53 s | SAT -> second, different K_31 witness (witness/sp_affine1_5_6_1_1_012345.json) |
| 18:24-18:36 | genfix: keep 28/27/26/25 of r6_n31's vertices fixed (3 random choices each), free everything else, +1 vertex | 32 | 4-192 s each | all 12 UNSAT |
| 18:08 (result) | Z5 5^6+1+1 and 5^6+2 (identity colours); Z3 3^10+2 / 3^10+1+1 with (012)(345) | 32 | 1-5 s | UNSAT |
| 18:33 (result) | Z3 3^10+1+1 (012); Z3 3^11 (012)(345); Z6 6^6 (012)(345) | 32, 33, 36 | 1500 s | TIMEOUT (undecided) |
| 18:16-18:33 | wide batch Z15/Z21/Z9/Z12 orbit mixes x colour perms (357 jobs done) | 32-36 | <=120 s | all UNSAT except timeouts: 33 15+15+3 (01234); 36 15+15+3+3 (01234); 36 9+9+9+9 (012)(345) and (012) |
| 18:26-18:46 | spec batch, non-cyclic groups: AGL(1,q)-type x->ax+b on copies of Z_q (q=3,5,7,11,13,17), multiplier acting on colours; AGL(1,9)-type on F9 copies; Z3xZ3 with colour actions; Z6xZ6 (36) (267 jobs) | 32, 33, 36 | <=200 s | all UNSAT except timeouts: S3-type on Z3 copies (33, 36), Z3xZ3 on 4x9 (36), several Z6xZ6 colour-action pairs (36) |
| 18:34-18:46 | hard cases rerun 2400 s: 32 16+16 (0123)(45) | 32 | 551 s | UNSAT |
| 18:42- | pipeline_div.sh: diverse K_31s (kissat seeds on Z5 / S3 specs), each tried +1 vertex with 27 / 26 vertices kept | 32 | running | so far all UNSAT |
| 18:42-19:02 | pipeline_div.sh: 8 diverse K_31s (kissat seeds, Z5 spec) each tried +1 vertex keeping 27 and 26 vertices fixed (S3 spec gave no K_31) | 32 | 15-70 s each | all 16 UNSAT (fix batch total: 29 UNSAT, 1 timeout) |
| 18:47-19:47 | batch_32b: Z8 (8^4, 8^3+4+4, 8^3+4+2+2), Z4 (4^8), Z7/Z13 types x colour perms incl. 4-cycles | 32 | 600 s cap | UNSAT: 8^4 id/(01), 8^3+4+4 (01)/(01)(23)/(0123), all 8^3+4+2+2; TIMEOUT: 8^4 with (01)(23),(01)(23)(45),(0123),(0123)(45); 8^3+4+4 (01)(23)(45),(0123)(45); 4^8 id,(01),(01)(23),(01)(23)(45); remainder not reached |
| 19:08 | 36: 15+15+3+3 with (01234) | 36 | 1487 s | UNSAT |
| 19:14 | 33: 15+15+3 (01234); 36: 9^4 (012)(345); 32: 3^10+1+1 (012) | 32-36 | 2400 s | TIMEOUT |
| 18:40-19:47 | z6z6 batch (Z6xZ6 regular on 36, colour actions incl. ones fixing 0,1,2), 144 pairs | 36 | 120 s | ~55 done: UNSAT or TIMEOUT (many timeouts); 5 pairs with a 6-cycle failed to build (setup error, not a result) |
| 19:47 | KILLED at stop time (undecided): 32 Z2 2^16 (01)(23) [44 min]; 36 9^4 (012) [39 min]; 32 3^10+2 (012) [31 min]; 32 Z2 2^15+1+1 (01)(23) [31 min]; 32 4^8 (0123)/(0123)(45) [6 min]; z6z6 (012)(345)x(012)(345) | 32, 36 | | unresolved |
| 19:49 | Lean kernel certs, box idle (decide +kernel, no native_decide), files + #print axioms | 30, 31 | 74 s / 104 s (n=31 peaks ~12.6 GB RAM) | BOTH COMPILE, 0 errors; fc_shape_fails depends only on [propext, Classical.choice, Quot.sound]. Split-by-colour fallback (Witness_r6_n31_split.lean) prepared but not needed, not compiled |

| 21:00 | overnight.sh started 20:58 (setsid nohup, box only): 32 jobs = 16 x N=32, 1 x N=33 (15+15+3 (01234)), 15 x N=36 (9^4 (012), 9^4 (012)(345), 6^6 (012)(345), the 5 Z6xZ6 setup failures now built with genfull2big MAXG=200000, 7 Z6xZ6 timeouts); 7 kissat at a time, memory gate 80% of RAM; hard stop 06:45 Dec 15. Results: overnight/RESULTS.tsv, finds: overnight/FOUND.txt. First results: 32 Z2 2^16 (01)(23) UNSAT (24 s), 32 Z2 2^15+1+1 (01)(23) UNSAT (22 s) | 32,33,36 | overnight | running |

| 2026-12-15 | Gemini: 4-partial-MOLS(6) + 2-colour CaDiCaL CEGAR (`D:\math-rag\erdos617_attack\mols_cegar.py`, `mols3_cegar.py`), 20 drop patterns each | 31-34 | 0.15 s/job | all UNSAT |
| 2026-12-15 | Gemini: 1,424 non-abelian/Platonic group-action CEGAR jobs (`platonic_sat.py`: A5=PSL(2,5) on P^1(F5), S4, A4, D8, D6, D5, Q8, Z2^3) | 32-36 | 144 s total | 1,264 UNSAT, 160 TIMEOUT (8 s cap) |
| 2026-12-15 | Gemini: Numba Full-CNF + CaDiCaL 1.9.5 (`platonic_fullcnf.py`) on 27 surviving K_32 non-abelian targets | 32 | 4-10 s (UNSAT), 120 s cap | 20 UNSAT (up to 2.45M clauses), 7 undecided (D5 rot5_ref, A4 Z3_half, Q8 V4_pairs, Z2^3 id) |
