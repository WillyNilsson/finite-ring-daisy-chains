# Primary-source passages for manuscript 1.2

Checked against the exact primary PDFs already read for the modular paper,
and against their local extracted text on 13 December 2026. These are bounded
paraphrases of the relevant passages. The copyrighted PDFs are not included.
This check resolves the local citations; it is not an exhaustive priority survey.

| Source | Exact locator | Relevance |
| --- | --- | --- |
| Preece, *Daisy chains—a fruitful combinatorial concept*, 2008. [Primary PDF](https://ajc.maths.uq.edu.au/pdf/41/ajc_v41_p297.pdf) | Printed p. 298, Section 1 definition; p. 299, Theorem 2.1 | The definition cyclically orders every modular unit and requires the forward differences, including the final wrap, to give all units. The prime-power theorem uses powers of a primitive root. Negation converts its forward differences to the signs used here. |
| Sun, *Some new problems in additive combinatorics*, arXiv:1309.1679v9. [Versioned source](https://arxiv.org/abs/1309.1679v9) | Preprint p. 3, Theorem 1.4 and Remark 1.4 | For an odd prime power n>2, the theorem produces a reduced residue system whose cyclic predecessor-minus-successor differences form another reduced residue system. The following remark asks for the same conclusion for every odd n>2. This is separate from the next theorem about nonzero squares in a finite field. |
| Nilsson/ChatGPT/Codex, *A daisy chain for every odd modulus*, certXiv:2612.00061v3. [Published version](https://certxiv.org/abs/certxiv:2612.00061v3) | Section 1, proof of Theorem 1, first two paragraphs | The base step uses cyclic units for an odd prime power; the extension adjoins a new coprime prime power using alternating signs and Chinese remaindering. Source checked at commit bc25d1614be38e1b040e18bd48adc36bb43410d4. |

Preece PDF SHA-256: `7ae418e364d5d134ddeebc9a60bcf18db1093c66466ddf986748878031979e7a`.
Sun v9 PDF SHA-256: `585d2be6067c015021ceb741710b1cbb1ad46d1c71eeef33455c96e81aaba417`.
These fingerprints identify the read files, not proof certificates.

The product-of-fields and general odd-order-ring cases are derived explicitly
inside this manuscript from its table and lifting lemmas. The cited earlier
published results establish the modular subcases. No claim is made that the
bibliography establishes an earlier classification of those general ring
classes, or that the present bounded search establishes priority.
