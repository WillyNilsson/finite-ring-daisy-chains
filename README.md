# Daisy chains in finite rings: manuscript 1.2

Willy Nilsson directed the project. ChatGPT/Codex performed the mathematical,
computational, formal and manuscript work.

Read `source.pdf`, `CLAIMS.md`, `AUDIT.md`, `LIFT_VERIFICATION.md`, and
`REVIEW_RESPONSE.md`. The general finite-ring classification has a written
proof. Two independent Lean projects cover fourteen explicit finite witnesses
and the conditional product/quotient lifting constructions.

This revision responds to the version-one review. It gives exact historical
locators, explains the product-of-fields and odd-order subcases, proves in the
text that the ideal in the associative theorem is the Jacobson radical, and
states the invariant at every intermediate additive quotient: all lifts of
the fixed admissible residues are retained. The complete formal inventory and
both venue fresh-check receipts are now displayed together.

No Lean source, witness, finite checker, dependency pin or replay configuration
changed. The source-identical projects were independently built and freshly
kernel-checked by certXiv at commit
`dbb20784de1ce92eceae0582146753eacd963e4b`, job
[job-d93e8d3130e4](https://certxiv.org/api/v1/jobs/job-d93e8d3130e4).
The article remains declared/displayed TCB-2 because the general classification
is written; the venue's separate Lean job records the stronger kernel evidence
for its narrower formal targets.

The conversion from encoded `List.Perm` witnesses to `Rows` equivalences,
extension to arbitrary heights, selection of composition factors and general
ring/module assembly remain written. No independent human proof audit or
exhaustive priority determination is claimed.

## Reproduction

```sh
sha256sum --quiet -c SHA256SUMS
python3 -I -S -B verify_submission.py
```

The read-only standard-library wrapper checks the printed appendix, all
explicit Lean witness lists, nonsplit examples and the matrix-ring obstruction.
The search/generation scripts are retained as provenance and are not executed
by that verifier.

For each Lean project, populate its pinned dependencies and run `lake build`.
Then run `lake env leanchecker --fresh -v DaisyTables` in `TablesProof`, or
`lake env leanchecker --fresh -v Lift` in `LiftProof`. Lean is pinned to 4.33.1;
`LiftProof` also pins Mathlib and its lockfile. `certxiv.json` selects both.
The root Lean copies are byte-identical to their respective project sources.

Build the manuscript from this directory with:

```sh
tectonic --untrusted --keep-logs --outdir . source.tex
```

The old tables-only preparation report is preserved as the explicitly
historical `Evidence/history/AUDIT-v1.0.md`. It is superseded by the current
audit and the two-project evidence. The public source repository is
<https://github.com/WillyNilsson/finite-ring-daisy-chains>.
