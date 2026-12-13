# Finite-ring daisy chains: submission preparation audit

13 December 2026. Project direction: Willy Nilsson. Technical work and this audit: ChatGPT/Codex.

## Decision

The written construction survives this bounded source review. The fourteen finite witnesses have now been independently replayed and freshly checked by the Lean kernel. The classification of finite rings remains a written theorem assembled from those witnesses, the abstract lifting operations and the ring/module reduction. This packet should be described at that scope.

A concrete packaging omission was repaired. At pinned `paper-review` commit `aec8694f601890141c55b430f49daa37ede489eb`, `papers/Rings` contains only the TeX manuscript and its review request. The manuscript invokes `cycles.txt` in its appendix and refers to `check_tables.py`; those payloads are absent from that folder. They were recovered from `Daisy-ordering-and-finite-rings-private.zip`, whose Rings manuscript is byte-identical to the current source, SHA-256 `892c0abe70cef07fd0a5f6e18dd5aef3a936d6f7e609487de608bbf150054eb9`.

The original mathematical source is unchanged. The restored appendix, tables and checkers allow the PDF to be built and the finite construction to be replayed. A new read-only wrapper additionally compares the printed appendix with the reconstructed cycles and the explicit Lean lists. The PDF was rebuilt successfully to six pages.

## What was checked mathematically

The obstruction from a residue field of order two is immediate: two units have difference zero after reduction. With two residue fields of order three, both coordinates must change sign at every step, preserving their ratio and preventing a cycle through all unit residues. The surjection of units through a nilpotent ideal gives the same necessity in the stated associative setting.

The additive lifting argument does not assume a splitting. Representatives of the quotient cycle give fixed offsets between fibers, and the table differences enumerate the kernel. The final row increments the column, so the cyclic wrap is included.

For two consecutive characteristic-two composition factors, multiplication by the central scalar two has image either zero or the whole intermediate simple factor. Thus the additive group is either elementary abelian of dimension 2d or a product of d cyclic groups of order four. The residue-field orders four and eight require pairing their layers. Pairing reserved layers across different local factors leaves at most one unpaired layer; that layer is incorporated in the initial unit subset, where the height-one witness is available. All later chain lengths are at least two. The other binary dimensions split into increments between four and seven. Odd-characteristic lifting occurs at an even cycle length because the initial unit product already contains an odd-order field factor.

In the associative extension the lifted idempotents need not be central. The decomposition into the additive groups e_i R suffices. The corner ring e_i R e_i has a nilpotent ideal and field quotient, so every simple left-module factor is that field. The central scalar 2e_i gives the same two-layer argument. No decomposition as a product of commutative rings is used there.

I found no missing hypothesis in these steps. This was a focused reconstruction, not an exhaustive independent rederivation of every external ring-theoretic result. The finite commutative decomposition is supported by [Stacks, Section 10.53](https://stacks.math.columbia.edu/tag/00J4). The cited [Bors–Wang paper](https://arxiv.org/abs/2207.09642) provides the orthomorphism background; its general generation result is not used as a substitute for the prescribed-height tables.

## Fresh verification and exact formal boundary

`verify_submission.py` runs in isolated standard-library Python. It reconstructs all fourteen cycles from the tabulated permutations, checks every relevant row difference, checks the height-one/two/three witnesses and the four/five-row extensions, compares every printed appendix row and every explicit Lean A/P/Q list, then checks the nonsplit and triangular-ring examples. The largest explicit cycle has 28,672 units. The M_2(F_2) negative example checks every admissible step's parity obstruction.

`TablesProof` is a standalone dependency-free Lean 4.33.1 project. All fourteen `DaisyTables.test01` through `test14` declarations compiled and passed `leanchecker --fresh -v DaisyTables`. The proof uses `decide +kernel`, not `native_decide`. The printed axiom reports contain only `propext`, `Classical.choice` and `Quot.sound`.

The original `Lift.lean` is included for inspection and its two constructions were read against the manuscript. This preparation's standalone build does not compile it or the full ring classification. The list-to-equivalence adapter, extension to arbitrary heights, composition-series assembly and ring classification are written arguments. A successful replay of the finite lists does not certify those steps by itself.

## Reproduction

```sh
python3 -I -S -B verify_submission.py
cd TablesProof
lake build
lake env leanchecker --fresh -v DaisyTables
cd ..
tectonic source.tex
```

The root `certxiv.json` explicitly selects the wrapper and the finite-witness Lean project. `SHA256SUMS` records the prepared files. No certXiv submission, public certificate or external review request occurred in this preparation. No priority claim is established by this bounded review.
