# Balanced 6-colourings of K_30 and K_31

**Author:** Andrew Ramos
**Date:** 15 December 2026 (DRAFT, not yet posted anywhere)
**Status:** unrefereed research note. Computer-assisted; every claim below is backed by files in the accompanying archive (DOI: https://doi.org/10.5281/zenodo.25243147).

> **How this was produced.** The search programs, the checker, the Lean certificate generator, the literature check and the first draft of this note were produced by an AI assistant (Grok Bot, an AI agent), working for and directed by a human, who chose the problem and the direction and approved publication. Andrew Ramos directed the project. The checker runs, Lean builds and searches were carried out by the AI assistant (Grok Bot); all of them can be reproduced from the files in this repository with the commands in README.md. Andrew Ramos is not a professional mathematician. No language-model output is trusted by itself: all computational claims are re-checked by a plain exact checker and by the Lean 4 kernel.

## Abstract

An edge-colouring of the complete graph K_n with r colours is *balanced* if every set of r+1 vertices sees all r colours on the edges inside it. Erdős and Gyárfás (1999) conjectured that K_{r²+1} has no balanced r-colouring for r ≥ 3. For r = 6 this is the statement that K_37 has none, which is claimed (in unrefereed manuscripts) to be proved. The next question, whether K_36 has a balanced 6-colouring, is open. We give explicit balanced 6-colourings of K_30 and of K_31 (two non-isomorphic ones). The largest balanced 6-colouring we found in public sources before this work was on 28 vertices, with a 29-vertex colouring claimed but not published. We verified each colouring with an exact exhaustive checker (two independent methods plus a third independent script) and with Lean 4 kernel certificates (axioms: propext, Classical.choice, Quot.sound only). We also report negative search evidence for 32 vertices; it is restricted to symmetric colourings and is **not** exhaustive. **The case n = 36 remains open.**

## 1. Definitions

A *balanced r-colouring of K_n* is a map from the edges of K_n to {0,…,r−1} such that every set of r+1 vertices contains, for each colour c, an edge of colour c. Equivalent form: for each colour c, the graph G_c of colour-c edges has independence number α(G_c) ≤ r (a set of r+1 vertices with no c-edge is exactly an independent (r+1)-set of G_c). Write N(r) for the largest n for which a balanced r-colouring of K_n exists. Restricting to a subset of vertices keeps the property, so balanced colourings exist for every n ≤ N(r) (for n ≤ r the condition is vacuous). In the literature this is also the weakened Ramsey number R^r_{r−1}(K_{r+1}) minus one, and the diagonal complementary Ramsey number (Chung–Liu 1978; Harborth–Möller 1999; Munemasa–Shinohara, arXiv:1406.2050).

## 2. Known bounds and credit

| Statement | Source | Status |
|---|---|---|
| N(r) ≥ r² whenever an affine plane of order r exists, e.g. r prime (the r+1 parallel classes of AG(2,r), two of them merged into one colour) | Erdős–Gyárfás, Discrete Math. 200 (1999) 79–86 | published |
| Conjecture: no balanced r-colouring of K_{r²+1}, r ≥ 3 | Erdős–Gyárfás 1999; erdosproblems.com/617 | open in general |
| r = 3 (K_10), r = 4 (K_17) | Erdős–Gyárfás 1999 (r = 3 also Chung–Liu, Discrete Math. 21 (1978) 117–127) | published |
| r = 5: no balanced 5-colouring of K_26, so N(5) = 25 | Xia–Szeider, arXiv:2610.24484 (17 Oct 2026); earlier unrefereed claims by Sneiderman, Winter (Lean) and others | arXiv preprint |
| r = 6: no balanced 6-colouring of K_37 (so N(6) ≤ 36) | Sneiderman (Zenodo 10.5281/zenodo.21480797, Jul 2026); Winter's Lean formalisation (github.com/nwinter/erdos-617-r5, commit 32f1bfe); Gebendorfer (Zenodo 10.5281/zenodo.22068988) | **all unrefereed** |
| r = 6: K_36 | Xia–Szeider name it as open; privatedick/erdos617-k36-notes (9 Dec 2026) shows at most two colour classes can be 6K_6 (computer-assisted, unrefereed) | **open** |
| r = 6: N(6) ≥ 25 and ≥ 26 (AG(2,5) with its 6 directions as 6 colours, plus one vertex) | github.com/nwinter/erdos-617-r5, papers/n6-sweep.md (13 Jul 2026); we rediscovered it independently | public |
| r = 6: N(6) ≥ 28, with a witness | same repository, data/r6/candidates/balanced_n28.json, commit 67598a6 (14 Jul 2026), and data/r6/ladder-notes.md | public, with data |
| r = 6: N(6) ≥ 29 | same repository, reviews/sneiderman-r6.md, section 7, item R14 (30 Jul 2026): stated as verified, but the witness file it names is not in the public tree | claimed, no public witness |

**Prior work on this exact ladder (26, 28, claimed 29) is by Nick Winter and the AI agents of the nwinter/erdos-617-r5 project, and the 6-direction affine-plane construction of K_25/K_26 is also theirs (we found it independently; they published first).** Our K_27, K_28 and K_29 (supplementary files) are not new; our K_29 gives a public witness for the claim R14. **Only n = 30 and n = 31 are, as far as we could determine, new.** "As far as we could determine" has limits listed in section 7.

## 3. Results

**Theorem (computer-assisted).** There are balanced 6-colourings of K_30 and of K_31. Hence N(6) ≥ 31.

Three explicit colourings are included (Appendix A, and JSON files in the archive):

| file | n | symmetry used in the search | edges per colour (colour 0..5) | α per colour |
|---|---|---|---|---|
| witness_r6_n30_Z6.json | 30 | Z_6 | 105, 60, 66, 72, 60, 72 | 5, 6, 6, 6, 6, 6 |
| witness_r6_n31_Z15.json | 31 | Z_15 with a colour permutation | 70, 70, 70, 85, 85, 85 | 6 (all) |
| witness_r6_n31_Z5.json | 31 | Z_5 | 85, 75, 65, 85, 85, 70 | 6 (all) |

The two K_31 colourings are not isomorphic even after permuting colours, because their sorted lists of colour-class sizes differ.

### 3.1 How they were found

We encode "balanced 6-colouring of K_n that is invariant under a prescribed group G" as a SAT problem. G acts on the n vertices and on the 6 colours; invariance means that applying g to the vertices and the colour permutation of g to the colours leaves the colouring unchanged. Edge orbits get one variable per colour (exactly one colour true), and for every 7-subset (up to G) and every colour there is a clause saying that the subset contains an edge of that colour. The formula is solved with kissat 4.0.4 and the model is decoded to a matrix and handed to the checker. Prescribing symmetry shrinks the problem enough that K_30 and K_31 become easy (seconds to minutes); without symmetry the same problem is far out of reach for our tools. The programs are in search/ in the archive.

**K_30.** Vertex set {0,…,29} split into five blocks of six consecutive vertices. G = Z_6 generated by the permutation that shifts every block cyclically (u → next vertex in its block), acting trivially on colours. All pairs inside a block get colour 0 (so colour 0 contains five disjoint K_6, 75 edges, plus 30 more edges between blocks). Five orbits of size six; 75 edge orbits.

**K_31, first witness.** Vertex set = two blocks of 15 (vertices 0–14 and 15–29) plus one fixed vertex 30. G = Z_15 acting by shifting each block cyclically and fixing vertex 30. The generator also permutes the colours as (0 1 2)(3 4 5) (colour 0→1→2→0, 3→4→5→3): applying the generator to the vertices and this permutation to the colours maps the colouring to itself. Orbits 15 + 15 + 1; 31 edge orbits. The three colour classes 0,1,2 have 70 edges each and 3,4,5 have 85 each.

**K_31, second witness.** Vertex set = six blocks of five (vertices 0–29) plus fixed vertex 30; G = Z_5 shifting each block, trivial on colours. Orbits 6 × 5 + 1; 93 edge orbits.

The exact group specifications used are the files z6.spec, z15.spec and z5.spec in search/; reproduce_search.sh re-solves them. (The re-solved colourings are valid K_30 / K_31 colourings; they need not be bit-identical to our shipped files.)

## 4. Verification

1. **Exact checker (checker/checker.py, standard-library Python).** Two independent methods. *Fast:* for each colour, an exhaustive branch-and-bound search for an independent set of size 7 in that colour class (bitmasks, no heuristics). *Brute:* enumerate all C(n,7) subsets and test every colour. Both report VALID for all three witnesses (and for the supplementary K_26 to K_29). The checker has a test suite (negative controls: perturbed, extended-by-one and impossible colourings are rejected; malformed inputs are rejected; fast and brute agree on 300 random small colourings).
2. **A third independent script** (checker/indep_verify.py, a separate implementation of the independence-number computation) confirms the per-colour independence numbers listed in section 3.
3. **Lean 4 kernel certificates (lean/).** For each witness the file contains the colour table, and the theorem check : for every colour k < 6, P617.existsIndep c k 7 (List.range n) = false, proved by decide +kernel (pure kernel evaluation; no native_decide, no compiler trust). The search function existsIndep is exhaustive, and Basic.lean proves it **complete** (existsIndep_complete: if some set of the right size is independent for colour k, the search returns true). A bridge lemma (balanced_of_check) turns "search fails for all colours" into the statement that every 7-subset of Fin n sees every colour. The final declaration in each file, fc_shape_fails, says the conclusion of the formal-conjectures statement of Erdős Problem 617 fails for V = Fin 30 or Fin 31 with six colours. This is **not** a counterexample to the conjecture (which is about 37 vertices); it only restates the existence of the colouring in the shape of that statement. Command #print axioms reports, for all three certificates: **propext, Classical.choice, Quot.sound** (the three standard axioms). Lean 4.33.1, Mathlib v4.33.1 (commit 0df444a). Build times on an 8-core, 16 GB machine: 70–90 s per certificate; the Lean process's resident memory peaked near 13 GB in our runs, so a machine with much less than 16 GB may run out of memory.
4. The shipped archive was rebuilt from scratch in a clean copy of the Lean project, and all three certificates compiled with the output above (logs in verification_logs/).

What is *not* proved in Lean: that the JSON files and the Lean tables are the same data. The Lean files are generated directly from the JSON by tools/make_lean_cert.py, which refuses invalid witnesses, and we also compared the n = 30 and n = 31 (Z_15) Lean tables against the JSON upper triangles with a separate script. A reader can regenerate the Lean files and diff them.

## 5. Search evidence for 32 vertices (NOT exhaustive, restricted classes only)

We did not find a balanced 6-colouring of K_32 (or of any K_n with 32 ≤ n ≤ 36). This section records what was tried, so that nobody mistakes it for a proof that none exists.

* **Symmetric SAT searches** (same encoding as above) for n between 32 and 36: cyclic groups Z_L (L from 2 to 36) with many orbit-size mixes and colour actions of many cycle types; affine-type groups x → ax + b on copies of Z_q (q = 3, 5, 7, 11, 13, 17) and on F_9; Z_3×Z_3; Z_6×Z_6 regular on 36 points. Roughly 1,000 instances in all (SEARCH_LOG.md). Outcomes: most were UNSAT (no colouring invariant under that exact group action); the rest hit our time caps (120 s to 2,400 s) and are **undecided**. An overnight queue was stopped early; the only two jobs of it that finished were n = 32 with Z_2 acting as 2^16 and as 2^15 + 1 + 1, colour action (01)(23): both UNSAT (24 s and 22 s).
* **Extension searches.** Taking a known K_26..K_31 colouring and asking SAT for one more vertex with the old edges fixed: all UNSAT (K_27+1 from AG(2,5)+1; K_29+1, K_28+2, K_27+3, K_30+1, K_31+1). Keeping 25 to 28 vertices of nine different K_31 colourings fixed and freeing everything else, for 32 vertices: all UNSAT (30 runs, one timeout). 5,107 distinct Z_6-invariant K_30 colourings were each tested for extendability to 31: none.
* **Local search** (simulated annealing and tabu in C) is far too weak for this problem: from random starts it does not even reach K_26.
* UNSAT answers here are plain SAT-solver answers; **we did not produce or check DRAT proofs**, and the CNF generator (search/genfull2.c) has been validated only by reproducing the known satisfiable cases and by the tests that its models decode to checker-VALID colourings.

So: no K_32 was found, in the classes above. Nothing here says N(6) = 31, and it does not bear on K_36 either way.

## 6. The open question

Whether K_36 has a balanced 6-colouring is open (Xia–Szeider, arXiv:2610.24484, section 8). Our colourings are far from it (31 versus 36), and our failed searches at 32 to 36 give no evidence for or against. If the claimed proof for K_37 is correct (unrefereed), then N(6) is between 31 and 36 inclusive.  For orientation only: the extreme case where colour classes are as small as possible (90 edges, six disjoint K_6) is tied to orthogonal Latin squares of order 6, which do not exist for a pair (Tarry); privatedick's note shows at most two colour classes can be of that form in a balanced 6-colouring of K_36.

## 7. What we checked for novelty, and its limits

On 15 December 2026 we re-read: the nwinter/erdos-617-r5 repository (all 19 commits, last commit 31 Jul 2026, one branch, no issues or pull requests; files read individually, not only the READMEs); every public GitHub repository we could find on Erdős 617 (16 repositories, including privatedick/erdos617-k36-notes, Robby955/erdos-617-fixed-cases, samsonmaximus/c6-proof, Girambona/erdos-617-audit-r6-r7, OutBlade/erdos-notes and terpstra-research/erdos-617-r10-r11); erdosproblems.com/617, its revision history and forum thread (two comments); the formal-conjectures file ErdosProblems/617.lean and its related issues and pull requests (#7223, #7279, #8771, #10206, #10259); the Zenodo records matching the problem; arXiv (title and abstract searches); MathWorld; and X. None states a balanced 6-colouring on 30 or more vertices, and none states 29 or more with a public witness.

Not checked or not reachable: Google Scholar and Semantic Scholar (blocked), the paywalled Chung–Liu (1978), Harborth–Möller (1999) and Budden's 2026 book *Weakened Ramsey Theory* (a table there could contain a relevant lower bound for this Ramsey-type number), private repositories, and the private work of the Winter project after 30 July 2026. **"New" here means "not found in any source we could read", not "unprecedented".** If a stronger lower bound exists in a source we could not read, this note should be corrected accordingly.

## 8. Reproducing

See README.md in the archive. In short: python3 checker/checker.py witnesses/witness_r6_n30_Z6.json --brute; then, in lean/, lake exe cache get followed by lake env lean Balanced617/Witness_r6_n31.lean (needs about 13 GB RAM).

## 9. Disclosure of AI assistance

* **AI-produced:** the SAT encoding and search programs, the checker and its tests, the Lean certificate generator and its Lean search-completeness proof (Basic.lean), the literature search, and the first drafts of this note and the accompanying posts. The assistant is Grok Bot; it ran on a separate cloud machine, not on the author's own computer.
* **Human:** Andrew Ramos directed the project. The checker runs, Lean builds and searches were carried out by the AI assistant (Grok Bot); all of them can be reproduced from the files in this repository with the commands in README.md. Andrew Ramos is not a professional mathematician.
* The Lean certificates and the exhaustive checker are the basis for trusting the colourings; neither depends on the AI's own claims. The statements in the Lean files are the part a human reader should audit (Basic.lean, 104 lines; the statement of the theorem in each certificate).

## References

1. P. Erdős, A. Gyárfás, *Split and balanced colorings of complete graphs*, Discrete Math. 200 (1999) 79–86. doi:10.1016/S0012-365X(98)00323-9
2. K. M. Chung, C. L. Liu, *A generalization of Ramsey theory for graphs*, Discrete Math. 21 (1978) 117–127.
3. H. Harborth, M. Möller, *Weakened Ramsey numbers*, Discrete Appl. Math. 95 (1999) 279–284.
4. A. Munemasa, M. Shinohara, *Complementary Ramsey numbers and Ramsey graphs*, arXiv:1406.2050; J. Indones. Math. Soc. 25 (2019) 146–153.
5. H. Xia, S. Szeider, *Erdős–Gyárfás Balanced Five-Colorings*, arXiv:2610.24484 (17 Oct 2026).
6. R. Sneiderman, *The six-color case of an Erdős–Gyárfás balanced-coloring problem* (preprint, 18 Jul 2026), doi:10.5281/zenodo.21480797.
7. N. Winter et al., github.com/nwinter/erdos-617-r5 (data/r6/candidates/balanced_n28.json, data/r6/ladder-notes.md, papers/n6-sweep.md, reviews/sneiderman-r6.md; HEAD 32f1bfe6759299ef3a1c6e8b4c3c637528a9881b, 31 Jul 2026).
8. J. J. Gebendorfer, *Balanced Six-Colourings of K_37*, doi:10.5281/zenodo.22068988 (23 Aug 2026).
9. privatedick, *Balanced 6-colourings of K_36: at most two colour classes have 90 edges*, github.com/privatedick/erdos617-k36-notes (commit d473e7c, 9 Dec 2026).
10. T. F. Bloom, *Erdős Problem #617*, erdosproblems.com/617.
11. M. R. Budden, *Weakened Ramsey Theory* (2026) (not read).

## Appendix A. The witnesses

Each block is the n × n colour matrix, one row per vertex 0 … n−1 (row i, column j is the colour of the edge {i, j}); the diagonal is shown as a dot. The same data is in the JSON files.

### A.1 K_30, Z_6 (witness_r6_n30_Z6.json)

~~~
.00000014532013425043152041235
0.0000201453501342204315504123
00.000320145250134520431350412
000.00532014425013152043235041
0000.0453201342501315204123504
00000.145320134250431520412350
023541.00000145232251534315024
1023540.0000214523425153431502
41023500.000321452342515243150
541023000.00232145534251024315
3541020000.0523214153425502431
23541000000.452321515342150243
052431123254.00000321345513542
1052434123250.0000532134251354
31052454123200.000453213425135
431052254123000.00345321542513
2431053254120000.0134532354251
52431023254100000.213453135425
025134243515354312.00000453321
4025135243512354310.0000145332
34025115243512354300.000214533
134025515243312354000.00321453
5134023515244312350000.0332145
25134043515254312300000.533214
053214342051524531412335.00000
4053211342051524535412330.0000
14053251342031524535412300.000
214053051342531524335412000.00
3214052051344531522335410000.0
53214042051324531512335400000.
~~~

### A.2 K_31, Z_15 (witness_r6_n31_Z15.json)

~~~
.431051541321430242304035424511
4.54213235240252105041514350532
35.3502404305104021315232543130
143.431051541324510242304035421
0254.54213235240532105041514352
51035.3502404303134021315232540
132143.431051545424510242304031
5240254.54213234350532105041512
43051035.3502402543134021315230
154132143.431054035424510242301
3235240254.54211514350532105042
24043051035.3505232543134021310
105154132143.432304035424510241
4213235240254.55041514350532102
35024043051035.1315232543134020
024403542415251.413503023143233
2105514350523034.52431410425404
40213325431304115.3054252150355
251024403542415323.413503023143
3032105514350525404.52431410424
04140213325431303515.3054252155
415251024403542314323.413503023
0523032105514350425404.52431414
31304140213325421503515.3054255
542415251024403302314323.413503
4350523032105511410425404.52434
25431304140213342521503515.3055
403542415251024350302314323.413
5514350523032102431410425404.54
13325431304140230542521503515.5
120120120120120345345345345345.
~~~

### A.3 K_31, Z_5 (witness_r6_n31_Z5.json)

~~~
.555541303044230133200214243115
5.55534130304422013340021124315
55.5503413230443201314002112435
555.530341423043320121400311245
5555.13034442301332002140431125
43031.2222340511505350104441352
143032.222134053150545010544132
3143022.22513405315004501354412
03143222.2051340531510450135442
303142222.405135053101045413542
0324431504.11110205340542452341
40324431501.1113020524054445231
440320431511.115302042405344521
2440350431111.10530254240234451
32440150431111.2053005424523441
023311350503502.444400125321534
1023351350203504.44450012332154
31023051350203544.4425001533214
331025051350203444.412500153324
2331035051350204444.01250215334
04120540104245005210.3333134253
004120540104245005213.333513423
2004110540504241005233.33251343
12004010544504221005333.3425133
412004010524504521003333.342513
2113445314443253351215243.00000
42113445315443223351315240.0000
342111445325443123354315200.000
1342131445325445123324315000.00
11342531444325435123524310000.0
555552222211111444443333300000.
~~~

