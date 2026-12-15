# Balanced 6-colourings of K_30 and K_31 (Erdős Problem 617, r = 6): data, checker, Lean certificates

Author: Andrew Ramos. DOI: https://doi.org/10.5281/zenodo.25243147. Licence: CC-BY-4.0 (see LICENSE.txt).

A *balanced 6-colouring of K_n* colours the edges of the complete graph on n vertices with 6 colours so that every 7 vertices see all 6 colours. This archive contains explicit balanced 6-colourings of K_30 and K_31 (two different ones), an exact checker, Lean 4 kernel certificates, and the programs that found them. The note (note.pdf / note.md) explains the background, what is and is not claimed, the credit to prior work, and the AI assistance. **It does not say anything about K_36, which remains open.**

## Contents

| path | what |
|---|---|
| note.pdf, note.md | the research note |
| witnesses/witness_r6_n30_Z6.json | balanced 6-colouring of K_30 |
| witnesses/witness_r6_n31_Z15.json | balanced 6-colouring of K_31 |
| witnesses/witness_r6_n31_Z5.json | a second, non-isomorphic balanced 6-colouring of K_31 |
| witnesses/supplementary/ | K_26 to K_29 (NOT new; see the note's credit table) |
| checker/checker.py, test_checker.py, indep_verify.py | exact checkers (Python 3 standard library only) and tests |
| lean/ | Lean 4 project (Balanced617): Basic.lean (verified decision procedure) and one certificate per witness |
| tools/make_lean_cert.py | generates a Lean certificate from a witness JSON |
| search/ | SAT-based search programs, group specs for the three witnesses, and SEARCH_LOG.md (including the negative results for 32 to 36 vertices) |
| verification_logs/ | raw outputs of the verification runs made on 15 Dec 2026 |

Witness file format: JSON with keys r, n, matrix (n×n, symmetric, diagonal −1, off-diagonal entries are colours 0..r−1), note.

## 1. Check the colourings (Python 3, no dependencies; seconds)

~~~
python3 checker/checker.py witnesses/witness_r6_n30_Z6.json            # expect: VALID: balanced 6-colouring of K_30
python3 checker/checker.py witnesses/witness_r6_n30_Z6.json --brute    # slower independent method, same verdict
python3 checker/checker.py witnesses/witness_r6_n31_Z15.json --brute   # VALID ... K_31
python3 checker/checker.py witnesses/witness_r6_n31_Z5.json --brute    # VALID ... K_31
python3 checker/indep_verify.py witnesses/witness_r6_n31_Z15.json      # third implementation; prints edges and independence number per colour
python3 checker/test_checker.py                                        # test suite; expect ALL PASS (writes checker/examples/)
~~~

Exit code of checker.py: 0 = VALID, 1 = INVALID, 2 = malformed file.

## 2. Check the Lean certificates (Lean 4.33.1 + Mathlib; needs about 13 GB RAM, 70–90 s each)

Install Lean via elan (https://github.com/leanprover/elan). Then:

~~~
cd lean
lake exe cache get                                   # downloads the prebuilt Mathlib (pinned in lake-manifest.json, commit 0df444a)
lake build Balanced617.Basic
lake env lean Balanced617/Witness_r6_n30.lean        # expect: 'P617Cert.Witness_r6_n30.fc_shape_fails' depends on axioms: [propext, Classical.choice, Quot.sound]
lake env lean Balanced617/Witness_r6_n31.lean        # same output for ...n31
lake env lean Balanced617/Witness_r6_n31_Z5.lean     # same output for ...n31_Z5
~~~

Run them one at a time, with nothing else heavy running. No output other than the axiom line (and no error) means success. To regenerate a certificate from a witness: `python3 tools/make_lean_cert.py witnesses/witness_r6_n30_Z6.json Witness_r6_n30 --tactic kernel` (overwrites the file in lean/Balanced617/).

What the Lean files say: Basic.lean defines an exhaustive search for 7 pairwise "colour-k-free" vertices and proves it complete (existsIndep_complete). Each certificate holds the colour table, checks by decide +kernel (pure kernel evaluation, no native_decide) that the search finds nothing for any of the six colours, and derives that every 7-subset of Fin n sees every colour. fc_shape_fails then restates this in the shape of the formal-conjectures Erdős-617 statement with 30 or 31 vertices; it is **not** a counterexample to the conjecture, which concerns 37 vertices.

## 3. Re-find the colourings (optional; needs gcc, kissat 4.0.4)

~~~
# build kissat 4.0.4 from https://github.com/arminbiere/kissat, then:
export KISSAT=/path/to/kissat
cd search
./reproduce_search.sh z15.spec /tmp/k31_z15.json 600   # about 10 s   -> VALID K_31
./reproduce_search.sh z5.spec  /tmp/k31_z5.json  600   # about 1 min  -> VALID K_31
./reproduce_search.sh z6.spec  /tmp/k30_z6.json  900   # about 3 min  -> VALID K_30
~~~

A spec file is: first line "n g" (vertex count, number of generators); then one line per generator with n vertex images followed by 6 colour images. The solver may return a different valid colouring than the shipped witness. search/SEARCH_LOG.md lists the other group families tried (including those for 32 to 36 vertices, which found nothing).

## 4. SHA-256 sums

~~~
ccf6d6115525e463dae626aafe9169310eac4f70b78fa42d20a99fea4cef7787  witnesses/witness_r6_n30_Z6.json
bc6c6248e4dcb071798f89e7460c1a72449c71d3ccda787117092d95ecd8f310  witnesses/witness_r6_n31_Z15.json
7ee9a674b34196281e5be725994833d00d248a756df1b3f7b6ecdc401af18caa  witnesses/witness_r6_n31_Z5.json
8f726e6f3ad43427e51c207f41f4954c0100032bf6b0d733947bace1dafa7b0f  checker/checker.py
8a25ba5079933a05bbebc4724fe66520394a36a68908cc0f32d3e15151181b95  checker/test_checker.py
fc74c2aff34fb2afb4aa9c2728f538516ed69f56ee83a24e7fbdecef39421daa  lean/Balanced617/Basic.lean
c17b9a0ca3f646def6fb82424797b212e5e6598c2d8d0cfce7e9f6e428a6f284  lean/Balanced617/Witness_r6_n30.lean
d9560ff08295fa93eb2d877168e6a9b0aed4767efd374169662cb4612109a078  lean/Balanced617/Witness_r6_n31.lean
8cc1355c952d550fd1388abf2bbbe5ddab764bd9dfe981595fcc07f6a57ce0dd  lean/Balanced617/Witness_r6_n31_Z5.lean
3aac669c7a910ec2389f4e4f921b605adf6ebf2d1e0c9b9cd0be4d33f3f5db71  lean/lean-toolchain
745b1fa7531bab97239e43101bc6fcb4071c0071e478e60767c35209aa0f541a  note.pdf
~~~

The full list of every file is in SHA256SUMS.txt (check with: sha256sum -c SHA256SUMS.txt from this directory).
