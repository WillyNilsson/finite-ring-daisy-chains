# Claim-to-proof map: manuscript 1.2

| Claim | Actual formal object | Exact scope |
| --- | --- | --- |
| Fourteen finite row witnesses | `DaisyTables.test01` through `DaisyTables.test14` | Explicit lists and their actual coordinatewise differences; `List.Perm` checked by `decide +kernel`, including the shifted closing edge. |
| Product lifting | `DaisyLift.product` | A checked definition constructing `Chain (B×S)` from a chain on B and the required `Rows` on S. Vertex and difference maps are equivalences. |
| Quotient lifting | `DaisyLift.pull` | A checked definition constructing a chain on the full preimage under a surjective additive homomorphism, given the quotient chain and kernel `Rows`. It does not assume the desired lifted chain. |
| Finite commutative-ring classification | Manuscript Theorem 1 | Written assembly. The list-to-equivalence adapter, arbitrary-height extension and ring/module reduction are not fully formalized. |
| Associative nilpotent-ideal extension | Manuscript final theorem | Written proof. The nilpotent ideal equals the Jacobson radical under the product-of-fields quotient assumption. |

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

`Rows` supplies concrete rowwise equivalences and ordinary/wrapped edge
identities. Translating the certified encoded lists into those equivalences
remains a written step. The general classification is not a premise of either
Lean project and is not an end-to-end conclusion of their formal targets.
