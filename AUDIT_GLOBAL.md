# Integration audit — 13 December 2026

## Archive integrity
Original import: 34 nested ZIP CRC checks passed. 43 SHA-256 manifests: 2,679 direct matches, no mismatches; 56 unresolved legacy paths in finite groups I, of which 50 have a unique same-hash basename match. Six paths remain unresolved: lean/CERTIFICATION.md, README.md, REPRISE.md, theorie/AUDIT.md, theorie/K6.md, theorie/RECENSEMENT.md. No substitute certificates fabricated. Consolidation: 52 manifest entries matched. Private review package: 129 entries matched (not published).

## Fresh technical executions
Python 3.13.5, SymPy 1.14.0, NetworkX 3.6.1, NumPy 2.3.5. pdfTeX 3.141592653-2.6-1.40.26 (TeX Live 2025/dev/Debian).
- GKK: python scripts/verify.py, exit 0. Exact rational reconstruction of the certificate also yielded the original Git blob identity, including original line endings.
- Independent domination: quadratic construction verifier, exit 0, all 994 connected graphs of orders 3–7 in the graph atlas. Historical cycle-5 and trace verifiers also completed with exit 0 in the local package. These finite checks are not general proofs.
- Q44: four local Python verifiers completed successfully; these results are reported as status only.
- Two-pass TeX builds for GKK, independent domination manuscript and supplement, and arrangements Phase 5 succeeded. Whitespace-normalized extracted text matched each supplied PDF. PDF byte identity of regenerated PDFs was not asserted.
- Initial parallel execution timeouts were retried sequentially where possible. No Holtz replay: python-flint unavailable and installation timed out. No Lean/Lake binaries available; no new Lean or Lean4Lean replay. No successful Q44 PDF recompilation established in this cycle.
- Seuil computation archive not identified in a 283-item ZIP library listing or the supplied import; alternative names or unavailable storage are possible.

## Publication boundary
GitHub is accessible through its authenticated connector but the local terminal cannot resolve github.com. Seven scientific text/data payloads were transferred with exact original Git blob identities. Binary PDFs, historical logs and other release files not transferred remain local. See SHA256SUMS (scientific payloads only). The original import and consolidation archives remain unchanged. No private conversation, third-party paper, new blanket licence or private Q44 package is added. Q44 historical source removed from current tree without rewriting history.

This is a documentary and technical verification, not a new independent full mathematical referee report.
