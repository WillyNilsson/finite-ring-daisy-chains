# Lifting verification, updated for manuscript 1.2

The existing lifting source was made standalone by replacing its external `DaisyChains` import with the needed Mathlib imports and the identical credited wrapped successor. One natural-number rewrite was type-qualified (`Nat.zero_add`). The mathematical product and pullback constructions were preserved.

`lake build` passed (590 jobs). `#print axioms DaisyLift.product` and `#print axioms DaisyLift.pull` each reported exactly `propext`, `Classical.choice`, and `Quot.sound`.

A single fresh `lake env leanchecker --fresh -v Lift` replay passed in 106.649 seconds, with peak child resident memory 1,384,856 KiB. It checked the complete transitive import graph of `Lift`. Logs and the machine-readable receipt are `lift-build.log`, `lift-kernel.log`, and `lift-kernel.json`. Pinned Mathlib artifacts were used for building; the fresh checker then replayed the imported declarations.

The earlier fourteen-witness evidence remains applicable because both witness source copies are byte-identical to the previous package. No new claim is made about the written ring-theoretic reduction. The manuscript's methodology paragraph and `CLAIMS.md` state the remaining boundary.

The root configuration explicitly includes both Lean projects. The manuscript and both proof sources now have the independent venue evidence below.

## Independent venue replay of both projects

The public job [job-d93e8d3130e4](https://certxiv.org/api/v1/jobs/job-d93e8d3130e4)
used Lean 4.33.1 at source commit
`dbb20784de1ce92eceae0582146753eacd963e4b`. Both `lake build` commands exited 0.
`lake env leanchecker --fresh DaisyTables` and
`lake env leanchecker --fresh Lift` each exited 0. The complete public log and
structured command/toolchain/revision/exit receipt are in
`Evidence/venue-lean-v1.log` and `Evidence/venue-fresh-receipt.json`.

The v1.2 manuscript edit preserves all proof inputs byte for byte;
`Evidence/proof-inputs-unchanged.json` records their hashes. No new local Lean
replay was necessary for this editorial revision. Its fresh verification
claim is precisely the retained venue result for those identical sources,
not a claim that the revised manuscript version has already been replayed.
