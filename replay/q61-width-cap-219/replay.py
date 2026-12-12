"""Exact finite evidence for proof.txt; standard library, no float decisions."""
from dataclasses import dataclass
from fractions import Fraction as F
from functools import total_ordering
from itertools import product
from pathlib import Path
import json


@total_ordering
@dataclass(frozen=True)
class K:
    a: F = F(0)
    b: F = F(0)

    def __post_init__(self):
        object.__setattr__(self, "a", F(self.a))
        object.__setattr__(self, "b", F(self.b))

    @staticmethod
    def of(x):
        return x if isinstance(x, K) else K(x)

    def __add__(self, x):
        x = K.of(x)
        return K(self.a + x.a, self.b + x.b)

    __radd__ = __add__

    def __neg__(self):
        return K(-self.a, -self.b)

    def __sub__(self, x):
        return self + (-K.of(x))

    def __rsub__(self, x):
        return K.of(x) - self

    def __mul__(self, x):
        x = K.of(x)
        return K(self.a*x.a + 2*self.b*x.b, self.a*x.b + self.b*x.a)

    __rmul__ = __mul__

    def __truediv__(self, x):
        x = K.of(x)
        den = x.a*x.a - 2*x.b*x.b
        assert den
        return self*K(x.a/den, -x.b/den)

    def sign(self):
        a, b = self.a, self.b
        if not a:
            return (b > 0) - (b < 0)
        if not b or a*b > 0:
            return (a > 0) - (a < 0)
        d = a*a - 2*b*b
        assert d
        return ((a > 0) - (a < 0))*((d > 0) - (d < 0))

    def __lt__(self, x):
        return (self - x).sign() < 0

    def __abs__(self):
        return -self if self.sign() < 0 else self

    def data(self):
        return [str(self.a), str(self.b)]


Z, S = K(), K(0, 1)
P, N, J = range(3)
LETTERS = "PNJ"


def matrices(p, q, r, tp, tn, rho):
    def trans(d, t):
        return ((t+d/2, t+d/2+r), (t-d/2+r, t-d/2))
    return (trans(p, tp), trans(-q, tn), ((rho+r, rho), (rho, rho+r)))


def step(x, e, p, q, r, tp, tn, rho):
    if e == J:
        return -x, rho, False
    y = x + (p if e == P else -q)
    z = min(r, max(-r, y))
    return z, (tp if e == P else tn) - abs(y-z)/2, y != z


def execute(word, x, params):
    gain = Z
    clips = 0
    for e in word:
        x, g, cut = step(x, e, *params)
        gain += g
        clips += cut
    return x, gain, clips


def graph(params, alphabet=(P, N, J)):
    xs, edges, index = [Z], [], {Z: 0}
    for x in xs:
        row = []
        for e in alphabet:
            y, g, cut = step(x, e, *params)
            if y not in index:
                index[y] = len(xs)
                xs.append(y)
                assert len(xs) < 2000
            row.append((index[y], g, cut))
        edges.append(row)
    return xs, edges


def maximum_cycle_mean(edges):
    # Karp's formula with a zero-cost super-source to every vertex.
    n = len(edges)
    ds = [[Z]*n]
    for _ in range(n):
        row = [None]*n
        for i, es in enumerate(edges):
            if ds[-1][i] is None:
                continue
            for j, g, _ in es:
                v = ds[-1][i] + g
                if row[j] is None or row[j] < v:
                    row[j] = v
        ds.append(row)
    lam = max(min((ds[n][v]-ds[k][v])/(n-k) for k in range(n)
                  if ds[k][v] is not None)
              for v in range(n) if ds[n][v] is not None)
    # Independent upper certificate: g <= lam + H(target)-H(source).
    h = [Z]*n
    for _ in range(n-1):
        out = list(h)
        for i, es in enumerate(edges):
            for j, g, _ in es:
                out[j] = max(out[j], h[i]+g-lam)
        h = out
    for i, es in enumerate(edges):
        for j, g, _ in es:
            assert g <= lam+h[j]-h[i]
    # A directed tight cycle independently supplies the lower certificate.
    def cycle_from(start):
        stack, active, done = [], {}, set()
        def visit(i):
            active[i] = len(stack)
            for e, (j, g, _) in enumerate(edges[i]):
                if g != lam+h[j]-h[i]:
                    continue
                stack.append((i, e))
                if j in active:
                    return list(stack[active[j]:])
                if j not in done:
                    found = visit(j)
                    if found:
                        return found
                stack.pop()
            active.pop(i)
            done.add(i)
            return None
        return visit(start)
    cyc = next(c for i in range(n) if (c := cycle_from(i)))
    assert sum((edges[i][e][1] for i, e in cyc), Z)/len(cyc) == lam
    return lam, h, cyc


def normal_form_checks():
    count = 0
    for r in [K(F(9, 8)), (1+S)/2, K(2)]:
        pars = K(1), S, r, K(1), Z, 1-S
        ms = matrices(*pars)
        for x in [-r, -r/2, Z, r/2, r]:
            a = (x/2, -x/2)
            for e, mat in enumerate(ms):
                b = tuple(min(a[i]+mat[i][j] for i in range(2)) for j in range(2))
                y, g, _ = step(x, e, *pars)
                assert b[0]-b[1] == y
                assert (b[0]+b[1])/2 == g
                count += 1
    return count


def offline_checks(pars):
    ms = matrices(*pars)
    cases = walks = 0
    for n in range(1, 6):
        for word in product(range(3), repeat=n):
            y, g, _ = execute(word, Z, pars)
            score = g-abs(y)/2
            for start in [None, 0, 1]:
                best = None
                for bob in product(range(2), repeat=n+1):
                    if start is not None and bob[0] != start:
                        continue
                    v = sum((ms[e][bob[k]][bob[k+1]] for k, e in enumerate(word)), Z)
                    best = v if best is None else min(best, v)
                    walks += 1
                if start is None:
                    assert best == score
                else:
                    row = ms[word[0]][start]
                    for e in word[1:]:
                        row = tuple(min(row[i]+ms[e][i][j] for i in range(2)) for j in range(2))
                    assert best == min(row)
                    d = max(abs(m[i][j]-m[ii][j]) for m in ms
                            for i in range(2) for ii in range(2) for j in range(2))
                    assert score <= best <= score+d
                cases += 1
    return {"word_start_cases": cases, "complete_bob_walks": walks}


def rotation(x, p, q, lower):
    e = P if x < lower+q else N
    y = x + (p if e == P else -q)
    assert lower <= y < lower+p+q
    return y, e


def main():
    out = {"arithmetic": "exact rational pairs a+b*sqrt(2)",
           "normal_form_cases": normal_form_checks()}
    pars = K(1), S, K(F(9, 8)), K(1), K(1), K(F(99, 100))
    xs, edges = graph(pars)
    lam, h, cyc = maximum_cycle_mean(edges)
    assert lam == K(F(2799, 2800))
    same_sign = [(i, e, j) for i, es in enumerate(edges)
                 for e, (j, _, cut) in enumerate(es)
                 if e != J and not cut and xs[i]*xs[j] > Z]
    assert same_sign
    ci = cyc[0][0]
    word = [e for _, e in cyc]
    y, gain, clips = execute(word, xs[ci], pars)
    assert y == xs[ci] and gain/len(word) == lam
    out["finite_wider_case"] = {
        "p": K(1).data(), "q": S.data(), "R": pars[2].data(),
        "rho": pars[5].data(), "states": len(xs), "edges": 3*len(xs),
        "value": lam.data(), "cycle_start": xs[ci].data(),
        "cycle": "".join(LETTERS[e] for e in word), "cycle_clips": clips,
        "same_sign_uncut_edges": len(same_sign),
        "sample_same_sign_edge": {
            "x": xs[same_sign[0][0]].data(),
            "letter": LETTERS[same_sign[0][1]],
            "y": xs[same_sign[0][2]].data()},
        "signed_states": [x.data() for x in xs],
        "upper_potential": [x.data() for x in h]}
    out["offline"] = offline_checks(pars)
    pair_data = []
    expected = [K(F(127, 116), F(-2, 29)), K(F(299, 300)), K(F(199, 200))]
    for alphabet, val in zip([(P, N), (P, J), (N, J)], expected):
        pair_xs, pair_edges = graph(pars, alphabet)
        vv, hh, cc = maximum_cycle_mean(pair_edges)
        assert vv == val and vv < lam
        pair_data.append({"alphabet": "".join(LETTERS[e] for e in alphabet),
                          "states": len(pair_xs), "value": vv.data(),
                          "cycle": "".join(LETTERS[alphabet[e]] for _, e in cc),
                          "cycle_start": pair_xs[cc[0][0]].data(),
                          "cycle_gain": sum((pair_edges[i][e][1] for i, e in cc), Z).data(),
                          "full_minus_pair": (lam-vv).data(),
                          "signed_states": [x.data() for x in pair_xs],
                          "upper_potential": [x.data() for x in hh]})
    out["finite_wider_pairs"] = pair_data

    r, slope, baseline = (1+S)/2, S-1, 2-S
    rho0 = 1-S
    assert baseline - 2*r*abs(slope) == rho0
    # Exact cap slacks on all branches: affine expressions need endpoints only.
    cap_cases = 0
    for radius in [r, K(2)]:
        for rho in [baseline-2*radius*abs(slope), baseline-2*radius*abs(slope)-1]:
            cappars = K(1), S, radius, K(1), Z, rho
            cuts = {-radius, radius, Z}
            cuts.update(x for x in [radius-1, S-radius] if -radius <= x <= radius)
            for x in cuts:
                for e in range(3):
                    y, g, _ = step(x, e, *cappars)
                    assert g <= baseline+slope*(y-x)
                    cap_cases += 1
    out["wide_cap_piecewise_endpoint_checks"] = cap_cases
    x, word, seen = Z, [], {Z}
    cappars = K(1), S, r, K(1), Z, rho0
    total = Z
    for n in range(1, 1001):
        y, e = rotation(x, K(1), S, -r)
        yy, g, cut = step(x, e, *cappars)
        assert yy == y and not cut
        total += g
        assert total == n*baseline+slope*y
        assert n*baseline-(F(1, 2)+abs(slope))*r <= total-abs(y)/2 <= n*baseline
        assert y not in seen
        seen.add(y)
        word.append(e)
        x = y
    out["critical_dense_prefix_distinct_states"] = len(seen)

    # A strict witness just 1/100 above the exact closed reflection threshold.
    rho = rho0+F(1, 100)
    eps = (rho-rho0)/(4*slope)
    prefix, x = [], Z
    while not x < -r+eps:
        x, e = rotation(x, K(1), S, -r)
        prefix.append(e)
        assert len(prefix) < 10000
    a, u = x, []
    while not x > r-eps:
        x, e = rotation(x, K(1), S, -r)
        u.append(e)
        assert len(u) < 10000
    b = x
    strictpars = K(1), S, r, K(1), Z, rho
    period = u+[J]+list(reversed(u))+[J]
    y, gain, clips = execute(period, a, strictpars)
    assert y == a and not clips
    rate = gain/len(period)
    assert rate > baseline
    y0, _, cuts0 = execute(prefix, Z, strictpars)
    assert y0 == a and not cuts0
    assert gain == len(period)*baseline+2*(slope*(b-a)+rho-baseline)
    assert all(e in period for e in [P, N, J])
    out["strict_above_cap"] = {
        "rho": rho.data(), "rho_minus_threshold": K(F(1, 100)).data(),
        "prefix": "".join(LETTERS[e] for e in prefix),
        "translation_word": "".join(LETTERS[e] for e in u),
        "period": "".join(LETTERS[e] for e in period),
        "period_length": len(period), "a": a.data(), "b": b.data(),
        "period_gain": gain.data(), "period_rate": rate.data(),
        "rate_minus_baseline": (rate-baseline).data(), "strict_clips": clips}
    Path(__file__).with_name("replay-output.json").write_text(json.dumps(out, indent=2)+"\n")
    print(json.dumps({k: v for k, v in out.items() if k not in
                      ["finite_wider_case", "finite_wider_pairs", "strict_above_cap"]}, indent=2))
    print("finite wider value:", lam.data(), "states:", len(xs), "period:", out["finite_wider_case"]["cycle"])
    print("strict near-contact period:", len(period), "gap:", (rate-baseline).data())


if __name__ == "__main__":
    main()
