# Independent domination: subdivision bounds

**Research Preview — 13 December 2026. Not peer reviewed.**

[Manuscript source](manuscript.tex) · [Supplement source](supplement.tex) · [Quadratic verifier](experiments/verify_quadratic.py).

The consolidated manuscript proves a quadratic bound in maximum degree for connected graphs of order at least three, and gives a degeneracy-dependent bound, conditional repair methods and explicit obstructions to specific techniques. The universal linear bound remains open.

Reproduce from this directory:
```sh
python -m pip install -r experiments/requirements.txt
python experiments/verify_quadratic.py
pdflatex -interaction=nonstopmode -halt-on-error manuscript.tex
pdflatex -interaction=nonstopmode -halt-on-error manuscript.tex
pdflatex -interaction=nonstopmode -halt-on-error supplement.tex
pdflatex -interaction=nonstopmode -halt-on-error supplement.tex
```
The finite atlas check passed for 994 connected graphs of orders 3–7. Both sources compiled and matched supplied PDF text after whitespace normalization. Additional historical verifiers and binary PDFs remain in the local release package pending transfer. No formal certification claimed. See [audit](../../../AUDIT_GLOBAL.md) and [priority register](../../../PRIORITY_REGISTER.md).
