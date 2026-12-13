"""Reproduce the exact combinatorial and matrix checks using Python's standard library."""
import argparse
import json
from collections import Counter, defaultdict
from fractions import Fraction
from functools import cache
from itertools import combinations, permutations
from math import comb, prod
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


@cache
def indices(mask):
    return tuple(i for i in range(mask.bit_length()) if mask & (1 << i))


def sign(sequence):
    return (-1) ** sum(a > b for a, b in combinations(sequence, 2))


def exponent(left, right, n):
    return tuple(((left >> i) & 1) + ((right >> i) & 1) - 1 for i in range(n))


def determinants(rows):
    """Cache Laplace expansions. Empty minor = 1. Rows can be integral or rational."""
    @cache
    def minor(left, right):
        if not left:
            return 1
        i = indices(left)[0]
        rest = left ^ (1 << i)
        return sum((-1) ** k * rows[i][j] * minor(rest, right ^ (1 << j))
                   for k, j in enumerate(indices(right)))
    return minor


def generic_central_identity(n):
    """Compare coefficients of every permutation monomial, for a generic matrix."""
    full = (1 << n) - 1
    half = n // 2
    for perm in permutations(range(n)):
        from_principals = 0
        from_cross_minors = 0
        for mask in range(full + 1):
            image = tuple(perm[i] for i in indices(mask))
            image_mask = sum(1 << i for i in image)
            if image_mask != mask and image_mask != full ^ mask:
                continue
            other_image = tuple(perm[i] for i in indices(full ^ mask))
            term_sign = sign(image) * sign(other_image)
            if mask == image_mask:
                from_principals += (-1) ** (half + len(image)) * term_sign
            if full ^ mask == image_mask:
                from_cross_minors += term_sign
        assert from_principals == from_cross_minors


def support_check(n):
    full = (1 << n) - 1
    distributions = Counter()
    bad = Counter()
    for left in range(full + 1):
        for right in range(full + 1):
            if left.bit_count() != right.bit_count():
                continue
            direction = exponent(left, right, n)
            r = (left & ~right).bit_count()
            assert sum(a == 0 for a in direction) == 2*r
            distributions[r] += 1
            if r > 2:
                bad[direction] += 1
    if n == 6:
        assert bad == {(0,)*6: 20}
    elif n == 7:
        assert len(bad) == 14
        assert all(sum(a*a for a in v) == 1 and count == 20 for v, count in bad.items())
    corners = [exponent(k, k, n) for k in range(full + 1)]
    assert all(sum(v[i]*v[j] for v in corners) == (2**n if i == j else 0)
               for i in range(n) for j in range(n))
    return dict(sorted(distributions.items()))


def polynomial_product(left, right):
    values = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            values[i+j] += a*b
    return values


def inspect_matrix(label, data):
    rows = data["rows"]
    n = len(rows)
    full = (1 << n) - 1
    masks = range(full + 1)
    det = determinants(rows)

    @cache
    def minor(left, right):
        return Fraction(det(left, right), data["denominator"] ** left.bit_count())

    a = [minor(k, k) for k in masks]
    assert all(x > 0 for x in a)
    char_plus = [sum(a[k] for k in masks if k.bit_count() == j) for j in range(n + 1)]
    hurwitz_matrix = [[char_plus[k] if 0 <= (k := 2*j-i+1) <= n else 0
                       for j in range(n)] for i in range(n)]
    hurwitz_det = determinants(hurwitz_matrix)
    hurwitz = [hurwitz_det((1 << j)-1, (1 << j)-1) for j in range(1, n+1)]

    mixed = defaultdict(Fraction)
    principal_real = defaultdict(Fraction)
    principal_imag = defaultdict(Fraction)
    pairs = []
    real_phase, imag_phase = (1,0,-1,0), (0,1,0,-1)
    for left in masks:
        for right in masks:
            v = exponent(left, right, n)
            phase = (left.bit_count() - right.bit_count()) % 4
            principal_real[v] += real_phase[phase] * a[left] * a[right]
            principal_imag[v] += imag_phase[phase] * a[left] * a[right]
            if left.bit_count() == right.bit_count():
                p = minor(left, right) * minor(right, left)
                mixed[v] += p
                if left < right:
                    pairs.append((left, right, (left & ~right).bit_count(), p))
    assert not any(principal_imag.values())
    assert all(principal_real[v] == mixed.get(v, 0) for v in principal_real)
    assert len(mixed) == 365
    constrained = [p for _, _, r, p in pairs if r <= 2]
    complementary = [p for _, _, r, p in pairs if r == 3]
    assert len(constrained) == 420 and len(complementary) == 10
    center = mixed[(0,)*n]
    assert center == 2*sum(complementary)
    assert center == -sum((-1)**k.bit_count() * a[k]*a[full ^ k] for k in masks)
    phi = sum(mixed.values())
    hess = [[sum(c*v[i]*v[j] for v, c in mixed.items()) for j in range(n)] for i in range(n)]
    hess_det = determinants(hess)
    if label == "lower_03D":
        almost = [p for _, _, r, p in pairs if r == 1]
        assert len(almost) == 240 and min(almost) == 0
        assert min(constrained) < 0
        assert all(hurwitz)
        deltas = [1] + hurwitz
        routh = [1] + [deltas[j]/deltas[j-1] for j in range(1, n+1)]
        assert sum(a*b < 0 for a,b in zip(routh, routh[1:])) == 2
        print("lower_03D: 240 order-one dispersion products verified; Routh first column:",
              ", ".join(map(str, routh)))
        # No rank assertion is needed for the sharp lower bound.
        rank = None
    elif label == "axis_outside_S2":
        expected = polynomial_product([1, 0, 1], polynomial_product([1,Fraction(7,4)], [1,3,3,1]))
        assert char_plus == expected
        assert min(constrained) < 0 and phi == 0
        # At a zero the derivative of the positive normalization drops out.
        re = [sum(a[k]*real_phase[k.bit_count()%4] for k in masks if k & (1 << i)) for i in range(n)]
        im = [sum(a[k]*imag_phase[k.bit_count()%4] for k in masks if k & (1 << i)) for i in range(n)]
        assert all(hess[i][j] == 2*(re[i]*re[j]+im[i]*im[j])
                   for i in range(n) for j in range(n))
        assert any(re[i]*im[j] != re[j]*im[i] for i,j in combinations(range(n), 2))
        rank = 2
    else:
        assert all(p >= 0 for p in constrained) and any(p < 0 for p in complementary)
        assert all(value > 0 for value in hurwitz)
        if label == "TH_02B":
            assert center == Fraction(-1,4) and constrained.count(0) > 0
            # S = diag(i,1,1,1,1,1). The transformed minors are i*f and -i*r.
            f, r = minor(21, 42), minor(42, 21)
            assert (f, r) == (1, Fraction(-1,8))
            imag_forward, imag_reverse = f, -r
            assert -imag_forward*imag_reverse == Fraction(-1,8)
            assert imag_forward*imag_reverse == Fraction(1,8)
            print("Complex diagonal similarity: alternating minors i and i/8; reciprocal product -1/8.")
        if label == "strict_02B":
            assert min(constrained) > 0
        assert all(hess_det((1 << j)-1, (1 << j)-1) > 0 for j in range(1,n+1))
        rank = n
    print(f"{label}: min principal={min(a[1:])}, constrained negatives={sum(p < 0 for p in constrained)},"
          f" zeros={constrained.count(0)}/420, C={center}"
          + (f", rank Hessian at D=I: {rank}" if rank is not None else ""))
    return {
        "principal_by_mask": list(map(str, a)),
        "reciprocal_pairs_left_right_dispersion_value": [[i,j,r,str(p)] for i,j,r,p in pairs],
        "central_coefficient": str(center),
        "det_zI_plus_A_descending": list(map(str, char_plus)),
        "hurwitz_leading_minors": list(map(str, hurwitz)),
        "phi_at_identity": str(phi),
        "hessian_at_identity": [list(map(str, row)) for row in hess],
        "hessian_rank_at_identity": rank
    }


def star_check():
    # Coefficients in the three independent edge ratios; mask encodes a squarefree monomial.
    coefficients = Counter()
    for mask in range(16):
        center = mask & 1
        edge_mask = sum(1 << j for j in range(3) if (mask >> (j+1)) & 1 == center)
        coefficients[edge_mask] += (-1)**mask.bit_count()
    assert all(coefficients[k] == 2*(-1)**(3-k.bit_count()) for k in range(8))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", type=Path, help="write the newly computed certificate at this path")
    args = parser.parse_args()
    if not __debug__:
        raise SystemExit("Run without -O: assertions are part of the verifier.")
    for size in (2,4,6):
        generic_central_identity(size)
    star_check()
    print("Generic polynomial coefficients: 2+24+720 permutation monomials; star: 8 coefficients.")
    for size in (6,7):
        counts = support_check(size)
        assert sum(counts.values()) == comb(2*size,size)
        print(f"n={size}: ordered pairs by dispersion {counts}; corner Gram matrix = {2**size} I.")
    inputs = json.loads((ROOT / "data/matrices.json").read_text(encoding="utf-8"))
    result = {name: inspect_matrix(name, data) for name, data in inputs.items()}
    if args.write:
        args.write.write_text(json.dumps(result, indent=1) + "\n", encoding="utf-8")
    else:
        expected = json.loads((ROOT / "data/certificates.json").read_text(encoding="utf-8"))
        assert result == expected, "Stored certificate differs from recalculation."
    print("OK")


if __name__ == "__main__":
    main()
