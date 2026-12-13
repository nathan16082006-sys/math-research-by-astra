# Collection audit — 2026-12-13

This is a technical and documentary audit, not a complete independent referee report. All unpublished mathematical results are candidates. No new Lean certification or external publication is claimed.

## Recovered local collection

- 34 selected original ZIPs passed CRC tests.
- 2,679 SHA-256 manifest entries matched; no mismatches; 56 unresolved legacy paths in the nested finite-groups I manifest.
- 19 separate PDFs preserved: 4 byte-identical with their paired archive PDF, 11 with identical extracted text but different bytes, 4 without a paired comparison.
- 21 fresh bounded replay attempts: 13 passed, 7 timed out at the 10-second per-command limit, 1 blocked by missing Python `flint` (Holtz). A timeout or dependency failure is not a mathematical counterexample.
- Successful checks include two Forests identities, SumFull stored checks, the independently supplied Merino–Welsh binary witness, MW III reductions, Tutte tree checks, H5-II certificates, finite-groups II algebraic certificates, Q44 sharpness witness, domination II, independent domination trace, PMAP and dispersion 07B.
- Seuil.pdf was recovered, but its source/certificate ZIP was not located.

## GitHub status

Catalogue, 11 original text source files with verified Git blob identities (see SOURCE_IMPORT.md), and pinned H5 and finite-groups II public submodules are published here. The selected binary files and remaining extracted materials were prepared locally as a reviewable import overlay; they are not yet all on this repository. Historical Lean logs are not fresh executions. Check original archive manifests against the original packages, not the filtered overlay.

The repository title does not attribute every result to Astra. Preserve per-project provenance (Astra, Neon, Sol, Codex and other agents where documented), previous authors' attributions, and applicable licensing. No blanket license or external submission has been created.
