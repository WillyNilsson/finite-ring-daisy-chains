# Finite-ring daisy chains: current scope audit

Manuscript 1.4, 13 December 2026. Project direction: Willy Nilsson.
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

The converse link needed by the title is explicit in manuscript 1.3: powers
of the Jacobson radical I stabilize, and a nonzero stable power M would have
a simple quotient T. The equations IM=M and IT=0 contradict each other on T.
Hence I is nilpotent. This is a written finite-module argument, not a new
Lean declaration.

The field-product subcase explicitly excludes factors of order two and
permits at most one factor of order three. The nonzero commutative odd-order
subcase explicitly permits at most one index-three maximal ideal; it does
not include F_3 × F_3. Tables require a finite nonempty set and positive height,
matching the positive width used by the lifting constructors.

The two-layer proof now states why the image of multiplication by the
central scalar 2 is a submodule of the simple bottom layer. In a corner ring
e_iRe_i the same argument uses its central scalar 2e_i, for a residue field
of characteristic two. Historical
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
from public manuscript 1.2 at commit
`92d653ffbbdd3b1ca836cdae3fad3f670c845de4`. The byte comparison is recorded in
`Evidence/proof-inputs-unchanged.json`. The PDF was rebuilt from its revised
source. No finite proof tests or local kernel replay were rerun for manuscript
1.3. The retained `Evidence/current-finite-replay.json` and its log describe
the successful manuscript-1.2 run; the unchanged checker and witness bytes
are identified separately from the changed prose.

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

## Manuscript 1.4 applicability clarification

The full-inverse-image invariant alone does not permit a lift through an arbitrary radical block. The written proof selects blocks whose kernels carry tables at the current chain height. The abstract and Section 4 now state both conditions and identify the exceptional F_4[t]/(t^2) starting set. The earlier theorem audit and all twenty proof/build/check inputs remain unchanged. `Evidence/manuscript-v1.4.json` binds the present source, rebuilt PDF and unchanged inputs. No new proof or finite-program execution is asserted.
