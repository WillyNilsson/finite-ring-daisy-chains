# Daisy chains in finite rings: manuscript 1.1

Willy Nilsson directed the project. ChatGPT/Codex performed the mathematical, computational, formal and manuscript work.

Read `source.pdf`, `CLAIMS.md`, `LIFT_VERIFICATION.md` and the earlier `AUDIT.md`. The general finite-ring classification has a written proof. Two separate Lean projects cover its explicit finite witnesses and its abstract lifting operations.

- `TablesProof` verifies all fourteen explicit witnesses by kernel reduction. Its source is unchanged from the previously fresh-checked package.
- `LiftProof` constructs a product chain and lifts a quotient chain through a surjective additive homomorphism, given the explicitly stated row equivalences and edge identities. It now builds independently and passed a fresh kernel replay of the entire import graph.

The conversion from the printed list witnesses to row equivalences, selection of composition factors, and general ring/module reduction remain written. Neither project assumes the full ring classification as a premise, and neither by itself proves that classification.

The root `Lift.lean` is byte-identical to the checked `LiftProof/Lift.lean`. The new project includes the wrapped successor directly, credited to the modular construction, so it does not depend on an unavailable `DaisyChains` module.

## Reproduction

Run `python3 -I -S -B verify_submission.py` from this directory. The read-only standard-library wrapper checks the printed appendix, all explicit Lean witness rows, nonsplit examples, and the matrix-ring obstruction. Search/generation scripts are retained for provenance but are not run by this verifier.

For each Lean project, populate its pinned dependencies, run `LEAN_NUM_THREADS=1 lake build`, and then `LEAN_NUM_THREADS=1 lake env leanchecker --fresh -v DaisyTables` in `TablesProof` or `LEAN_NUM_THREADS=1 lake env leanchecker --fresh -v Lift` in `LiftProof`. Lean is pinned to 4.33.1; `LiftProof` pins Mathlib and its lockfile. `certxiv.json` selects both projects explicitly.

The manuscript source/PDF agree and retain the precise formal boundary. No independent human proof audit or exhaustive priority determination is claimed.
