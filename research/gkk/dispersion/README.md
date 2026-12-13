# Dispersal thresholds and D-stability

**Research Preview — 13 December 2026. Not peer reviewed.**

[Manuscript source](manuscript.tex) · [Verifier](scripts/verify.py) · [Matrices](data/matrices.json) · [Exact certificate](data/certificates.json).

The manuscript gives a sufficient dispersal condition for even order and sharp threshold two in order six over the real and complex fields, within its stated matrix class. No tau assumption is needed; the permitted zero minor products are treated. Higher-order optimality and order seven are not settled.

Reproduce from this directory:
```sh
python scripts/verify.py
pdflatex -interaction=nonstopmode -halt-on-error manuscript.tex
pdflatex -interaction=nonstopmode -halt-on-error manuscript.tex
```
Python 3.13.5 standard library. The exact verifier passed locally; the TeX build succeeded and matched supplied PDF text. The original binary PDF is not yet on GitHub. No Lean certification or definitive priority claim. See [audit](../../../AUDIT_GLOBAL.md) and [priority register](../../../PRIORITY_REGISTER.md).
