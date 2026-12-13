# Claim-to-proof map

| Claim | Actual formal object | Scope |
|---|---|---|
| Fourteen finite row witnesses | `DaisyTables.test01` through `DaisyTables.test14` | Exact lists and permutation identities, checked by `decide +kernel`. |
| Product lifting | `DaisyLift.product` | Constructs an actual `Chain` on a Cartesian product from `Chain S` and `Rows T c.len`. Vertices and outgoing differences are equivalences onto the stated set; the closing edge is included. |
| Quotient lifting | `DaisyLift.pull` | A surjective additive homomorphism, a quotient chain, and the specified kernel row data construct a chain on the full preimage. Surjectivity supplies representatives; it does not supply the desired chain. |
| Finite commutative-ring classification | Theorem 1 of the manuscript | Written proof, with finite witnesses and lifting ingredients separately formalized. The composition-series/ring reduction and list-to-equivalence adapter are not formalized. |
| Associative nilpotent-ideal extension | Manuscript extension | Written proof under the stated product-of-fields quotient assumption. |

`Rows` is a concrete certificate with rowwise equivalences and explicit ordinary and wrapped edge equations. Its existence in the required ring factors is part of the written construction. A passing build is not an end-to-end formalization of the ring classification.
