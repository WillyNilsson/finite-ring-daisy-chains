# Independent lifting project, 13 December 2026

The existing lifting source was made standalone by replacing its external `DaisyChains` import with the needed Mathlib imports and the identical credited wrapped successor. One natural-number rewrite was type-qualified (`Nat.zero_add`). The mathematical product and pullback constructions were preserved.

`lake build` passed (590 jobs). `#print axioms DaisyLift.product` and `#print axioms DaisyLift.pull` each reported exactly `propext`, `Classical.choice`, and `Quot.sound`.

A single fresh `lake env leanchecker --fresh -v Lift` replay passed in 106.649 seconds, with peak child resident memory 1,384,856 KiB. It checked the complete transitive import graph of `Lift`. Logs and the machine-readable receipt are `lift-build.log`, `lift-kernel.log`, and `lift-kernel.json`. Pinned Mathlib artifacts were used for building; the fresh checker then replayed the imported declarations.

The earlier fourteen-witness evidence remains applicable because both witness source copies are byte-identical to the previous package. No new claim is made about the written ring-theoretic reduction. The manuscript's methodology paragraph and `CLAIMS.md` state the remaining boundary.

The six-page PDF was rebuilt from the revised source. The root configuration explicitly includes both Lean projects. Publication and the venue's independent replay are separate from these local results.
