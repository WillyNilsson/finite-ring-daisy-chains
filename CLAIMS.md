# Claim-to-proof map: manuscript 1.4

Manuscript 1.4 makes the written lifting applicability explicit: the selected additive kernel must have a table at the current chain height, in addition to the full-inverse-image condition. The exceptional initial two-layer unit set is identified. No formal target or proof/build/check input changes.

| Claim | Actual formal object | Exact scope |
| --- | --- | --- |
| Fourteen finite row witnesses | `DaisyTables.test01` through `DaisyTables.test14` | Explicit lists and their actual coordinatewise differences; `List.Perm` checked by `decide +kernel`, including the shifted closing edge. |
| Product lifting | `DaisyLift.product` | A checked definition constructing `Chain (B×S)` from a chain on B and the required `Rows` on S. Vertex and difference maps are equivalences. |
| Quotient lifting | `DaisyLift.pull` | A checked definition constructing a chain on the full preimage under a surjective additive homomorphism, given the quotient chain and kernel `Rows`. It does not assume the desired lifted chain. |
| Finite commutative-ring classification | Manuscript Theorem 1 | Written assembly. The list-to-equivalence adapter, arbitrary-height extension and ring/module reduction are not fully formalized. |
| Associative nilpotent-ideal extension | Manuscript final theorem | Written proof. The nilpotent ideal equals the Jacobson radical under the product-of-fields quotient assumption. The text also proves that the Jacobson radical of every finite ring is nilpotent, completing the link to the title. |

Manuscript 1.3 changes no formal target. The field-product and odd-order
subcases explicitly retain the residue restrictions. Tables are on finite
nonempty sets at positive heights. The two-layer argument identifies the
image of the central scalar 2 as a submodule of the simple bottom layer;
in a noncommutative corner the scalar is its central element `2e_i`.

## Complete declaration inventory

The witness theorems are
`DaisyTables.test01`, `DaisyTables.test02`, `DaisyTables.test03`,
`DaisyTables.test04`, `DaisyTables.test05`, `DaisyTables.test06`,
`DaisyTables.test07`, `DaisyTables.test08`, `DaisyTables.test09`,
`DaisyTables.test10`, `DaisyTables.test11`, **`DaisyTables.test12`**,
**`DaisyTables.test13`**, and **`DaisyTables.test14`**.
The last three certify, respectively, the heights-two/three split witness in
four binary coordinates, the height-one split witness in six binary
coordinates, and the heights-two/three witness in those six coordinates.

The four lifting helper theorems are the source-private `pack_next_inner`
and `pack_next_wrap`, plus `DaisyLift.pack_at` and `DaisyLift.fiber_at`.
The public constructions **`DaisyLift.product`** and **`DaisyLift.pull`**
are definitions returning `Chain` structures with proof fields. They are
kernel-checked, although they are not syntactically declared as theorems.
Thus the venue's count of eighteen theorems is fourteen tests plus four
helpers; it does not count these two definitions as additional theorems.

The version-one structured public record displayed only four helpers and
`test01`–`test11`. That abbreviated list is not the complete compiled inventory.
The public replay log explicitly records `test12`–`test14`, both construction
axiom lists, and successful fresh checks of both complete modules. The exact
commands, toolchain, source revision and exits are preserved in
`Evidence/venue-fresh-receipt.json` and `Evidence/venue-lean-v1.log`.

`Rows` supplies a positive width, concrete rowwise equivalences and
ordinary/wrapped edge identities. At the positive height of `Chain`, these
equivalences require a nonempty table set. Translating the certified encoded lists into those equivalences
remains a written step. The general classification is not a premise of either
Lean project and is not an end-to-end conclusion of their formal targets.
