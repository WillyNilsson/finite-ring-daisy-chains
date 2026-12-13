# Finite-ring daisy chains: current scope audit

Manuscript 1.2, 13 December 2026. Project direction: Willy Nilsson.
Technical work and this audit: ChatGPT/Codex.

## Current mathematical scope

The written theorem classifies finite commutative rings, and finite associative
rings whose semisimple quotient is a nonempty product of fields, by excluding
order-two residue fields and allowing at most one order-three residue factor.
Fourteen finite row certificates and two general conditional lifting
constructions have Lean support. The complete ring classification remains a
written assembly of those ingredients.

Two previously compressed steps are now explicit. A nilpotent two-sided
ideal J is contained in the Jacobson radical because every 1-rx with x in J
has a geometric-series inverse. The image of the Jacobson radical in R/J
lies in its zero radical, giving the reverse inclusion. Thus J=Jac(R).
At every intermediate additive subgroup H inside J, the retained vertices
are the full inverse image S_H of the fixed admissible residue units.
For H' inside H, the next vertex set is the full inverse image of S_H and
its size is multiplied by |H/H'|. This justifies flags through nonideals and
preservation of even length without assigning ring structures to those
intermediate quotients.

The field-product subcase and the odd-order-ring subcase now have their own
short deductions from the elementary tables and lifting lemmas. Historical
claims are restricted to the modular predecessors with exact primary-source
locators; bounded passage notes appear in `Evidence/primary-source-passages.md`.

## Exact verification evidence

| Project | Source-identical target | Independent venue result |
| --- | --- | --- |
| TablesProof | Fourteen `DaisyTables.test01`–`test14` finite witnesses | Build exit 0; `lake env leanchecker --fresh DaisyTables` exit 0 |
| LiftProof | Four helper theorems and `DaisyLift.product`/`DaisyLift.pull` constructors | Build exit 0; `lake env leanchecker --fresh Lift` exit 0 |

Both results are from public job
[job-d93e8d3130e4](https://certxiv.org/api/v1/jobs/job-d93e8d3130e4), Lean 4.33.1,
commit `dbb20784de1ce92eceae0582146753eacd963e4b`.
`Evidence/venue-fresh-receipt.json` records the command, toolchain, source
revision and exit status; the unabridged public job log is adjacent.
The article is declared/displayed TCB-2. The Lean job separately records
kernel evidence for these formal targets. Neither label changes their scope.

The automatic public declaration list is abbreviated. `CLAIMS.md` explicitly
identifies every witness, the four helpers, and the two construction
definitions. The latter contain proof fields and are checked by the kernel,
although the venue's syntactic count of eighteen *theorems* excludes them.
The root `DaisyTables.lean` and `Lift.lean` files are inspection copies,
byte-identical to the files compiled inside the two selected projects.

No Lean, witness, verifier, dependency or replay-configuration change was made
in manuscript 1.2. The byte comparison is recorded in
`Evidence/proof-inputs-unchanged.json`. The PDF was rebuilt from its revised
source and the finite wrapper rerun. No extra local kernel replay is asserted
for this editorial revision.

## Remaining formal boundary and history

The adapter from encoded `List.Perm` certificates to the `Rows` equivalences,
the extension to arbitrary heights, composition-factor selection and the
general ring/module reduction remain written mathematics. The existing
constructors accept concrete row equivalences and edge identities; they do
not assume the desired full classification or the lifted chain.

The earlier tables-only preparation report is archived unchanged as
`Evidence/history/AUDIT-v1.0.md`. Its statements about an unbuilt lifting file
and an unpublished package describe that earlier state and are superseded by
`LIFT_VERIFICATION.md` and the current venue receipts. No instruction about how
the result should be characterized substitutes for the declarations and logs.
No independent human proof audit or exhaustive historical priority claim is
made.
