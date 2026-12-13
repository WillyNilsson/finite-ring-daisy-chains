# Daisy chains in finite rings: manuscript 1.4

Willy Nilsson directed the project. ChatGPT/Codex performed the mathematical,
computational, formal and manuscript work.

Read `source.pdf`, `CLAIMS.md`, `AUDIT.md`, `LIFT_VERIFICATION.md`, and
`REVIEW_RESPONSE.md`. The general finite-ring classification has a written
proof. Two independent Lean projects cover fourteen explicit finite witnesses
and the conditional product/quotient lifting constructions.

The preceding manuscript 1.3 responded to the public review of
[certXiv:2612.00069v2](https://certxiv.org/abs/certxiv:2612.00069v2), whose source
is `92d653ffbbdd3b1ca836cdae3fad3f670c845de4` and whose manuscript number is 1.2.
Manuscript 1.3 proves the finite-radical nilpotence link, states the residue
restrictions in both easy subcases, requires a nonempty table set, and explains
the central-scalar submodule dichotomy, including the noncommutative corner.
Its classification and formal boundary are unchanged.

The complete formal inventory is **fourteen witness theorems** (`test01`–`test14`),
**four lifting helper theorems**, and **two proof-bearing constructor
definitions**, `DaisyLift.product` and `DaisyLift.pull`. The venue's syntactic
count of eighteen theorems excludes those two definitions. Its abbreviated
structured list ending at `test11` does not replace the complete inventory in
`CLAIMS.md` and the successful whole-module replay log.

For that preceding revision, no Lean source, witness, finite checker, dependency pin or replay configuration
changed from manuscript 1.2. No proof tests were rerun for that prose revision;
the PDF was rebuilt. The source-identical projects were independently built and freshly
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

## Manuscript 1.4 / certXiv version 4

This clarification responds to public version-3 review `rev-9a6a18d7ff83`.
The full-inverse-image property is only one hypothesis of the lifting lemma.
Every selected kernel must also carry a table at the current chain height.
The abstract and Section 4 now state both conditions, and the two-layer
`F_4[t]/(t^2)` initial set makes the exceptional start explicit. The main
classification, constructions, formal scope and all twenty proof/build/check
inputs are unchanged from public commit
`aa048d2e813575f0596d8b31d4cd228275e76856`.

The earlier paragraphs describe manuscript 1.3's historical changes. The
article's inherited initial-publication note concerns manuscript 1.1; the
version-4 revision note and exact source-commit field identify this release.
No new Lean or finite-program execution is claimed for manuscript 1.4.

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

`references.bib` matches the five entries printed in the manuscript. The
historical passage notes are explicitly bounded paraphrases, not quotations
or independent proof certificates.
