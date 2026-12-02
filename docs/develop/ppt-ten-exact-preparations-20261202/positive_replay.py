"""Outward interval replay of the exact ten-outcome realization on the full interval."""
from pathlib import Path

import exact_replay as base
import positive_data as chart
from exact_replay import F, I, S, arith, dot, exact_inverse, multiply

base.chart = chart
EPS_CENTER = F(1, 2*10**8)
EPS_SCALE = F(1, 10**8)
RADIUS = F(1, 10**11)


class Deviation(arith["D"]):
    """Enclose an expression and its change under a box perturbation."""

    def __init__(self, ref, delta=0):
        self.ref, self.delta = I.coerce(ref), I.coerce(delta)

    @staticmethod
    def coerce(value):
        return value if isinstance(value, Deviation) else Deviation(value)

    def __add__(self, other):
        other = self.coerce(other)
        return Deviation(self.ref+other.ref, self.delta+other.delta)

    __radd__ = __add__

    def __neg__(self):
        return Deviation(-self.ref, -self.delta)

    def __sub__(self, other):
        return self+-self.coerce(other)

    def __rsub__(self, other):
        return -self+other

    def __mul__(self, other):
        other = self.coerce(other)
        return Deviation(self.ref*other.ref,
                         self.ref*other.delta+self.delta*other.ref+self.delta*other.delta)

    __rmul__ = __mul__


def linear_coefficients(samples, nodes):
    inverse = exact_inverse([[F(node)**j for j in range(len(nodes))] for node in nodes])
    return [[dot(row, values) for values in zip(*samples)] for row in inverse]


def vector_bound(coefficients):
    """Absolute coefficient sums for polynomials on |s| <= 1/2."""
    return [sum(F(v.abs_units(), S*2**j) for j,v in enumerate(col))
            for col in zip(*coefficients)]


def read_numbers(name):
    return [F(v) for v in getattr(chart, name).split()]


def residual(params, data, eps):
    return base.evaluate_polynomial(params, data, I(eps))[0]


def get_preconditioner(params, data):
    _, jac, _ = base.evaluate_polynomial(params, data, I(EPS_CENTER), True)
    midpoint_inv = base.inv_mid(jac)
    return [[I.box(I(x).l, I(x).l) for x in row] for row in midpoint_inv]


def rounded_point(value):
    """Round a rational to a fixed denominator used to store the exact center."""
    return F(round(value*10**28), 10**28)


def refine_center():
    """Choose exact rational predictor data. This is optional for replay."""
    data = base.setup()
    p = read_numbers("CENTER")
    precond = get_preconditioner([I(v) for v in p], data)
    for _ in range(4):
        ff = residual([I(v) for v in p], data, EPS_CENTER)
        disp = [dot(row,ff).mid() for row in precond]
        print("Center update", float(max(map(abs,disp))), flush=True)
        for j,d in zip(chart.FREE,disp):
            p[j] = rounded_point(p[j]-d)
    p_ints = [I(v) for v in p]
    one_up = residual(p_ints,data,EPS_CENTER+EPS_SCALE)
    one_down = residual(p_ints,data,EPS_CENTER-EPS_SCALE)
    first = [(a-b)/2 for a,b in zip(one_up,one_down)]
    slope = [F() for v in p]
    for j, row in zip(chart.FREE,precond):
        slope[j] = rounded_point(-dot(row,first).mid())
    nodes = list(range(-2,4))
    sample = [residual([I(x+s*v) for x,v in zip(p,slope)],data,
                       EPS_CENTER+s*EPS_SCALE) for s in nodes]
    second = linear_coefficients(sample,nodes)[2]
    curve = [F() for v in p]
    for j, row in zip(chart.FREE,precond):
        curve[j] = rounded_point(-dot(row,second).mid())
    path = Path(chart.__file__)
    source = path.read_text().split("CENTER =")[0]
    with path.open("w") as f:
        f.write(source)
        for key, values in (("CENTER",p),("SLOPE",slope),("CURVATURE",curve)):
            f.write(key+" = \"\"\"\n")
            for j in range(0,len(values),5):
                f.write(" ".join(str(x) for x in values[j:j+5])+"\n")
            f.write("\"\"\"\n")


def norm_rows(flat):
    size = len(chart.FREE)
    return max(sum(flat[i:i+size]) for i in range(0,len(flat),size))


def certify():
    data = base.setup()
    p, slope, curve = [read_numbers(v) for v in ("CENTER", "SLOPE", "CURVATURE")]
    free = set(chart.FREE)
    assert len(p) == len(slope) == len(curve) == 95
    assert len(free) == 91 and free <= set(range(95))
    assert all(not (slope[i] or curve[i]) for i in range(95) if i not in free)
    precond = get_preconditioner([I(v) for v in p], data)
    print("Exact midpoint preconditioner constructed.", flush=True)

    # The composition f(c(s),eps(s)) has degree at most eight.
    # Its parameter Jacobian along that path has degree at most six.
    nodes = list(range(-4,5))
    point_values, point_jacs = [], []
    for s in nodes:
        center = [I(x+s*v+s*s*w) for x,v,w in zip(p,slope,curve)]
        f, jac, _ = base.evaluate_polynomial(center, data, I(EPS_CENTER+s*EPS_SCALE), True)
        point_values.append([dot(row,f) for row in precond])
        if abs(s)<=3:
            point_jacs.append([I(i==j)-x for i,row in enumerate(multiply(precond,jac))
                               for j,x in enumerate(row)])
    offset = max(vector_bound(linear_coefficients(point_values,nodes)))
    assert offset < RADIUS/10
    print("Center displacement divided by radius < 1/10.",flush=True)
    path_norm = norm_rows(vector_bound(linear_coefficients(point_jacs, list(range(-3,4)))))
    assert path_norm < F(7,20)
    print("Derivative variation along the center path < 7/20.",flush=True)

    interval = I.box(I(F(-1,2)).l,I(F(1,2)).u)
    # Evaluate the interval square without dependency overestimation.
    square = I.box(0,I(F(1,4)).u)
    path_box = [I(x)+v*interval+w*square for x,v,w in zip(p,slope,curve)]
    eps = I.box(0,I(F(1,10**8)).u)
    box_radius = I(RADIUS)
    perturb = I.box(-box_radius.u, box_radius.u)
    dev = [Deviation(value,perturb if j in free else I())
           for j,value in enumerate(path_box)]
    _, jac, _ = base.evaluate_polynomial(dev,data,eps,True)
    changes = [[Deviation.coerce(x).delta for x in row] for row in jac]
    off_path = max(F(sum(entry.abs_units() for entry in row), S)
                   for row in multiply(precond,changes))
    print("Off-path derivative bound",float(off_path),flush=True)
    assert path_norm+off_path < F(2,5)
    print("Total derivative error < 2/5.",flush=True)

    box = [v+perturb if i in free else v for i,v in enumerate(path_box)]
    _,_,matrices,atoms,kernel=base.evaluate(box,data,eps)
    base.certify_support(kernel)
    base.certify_effects(matrices,atoms,data[1],eps)
    assert all(0 <= pivot < 4 for pivot in chart.PIVOTS)
    assert sum(coeff[3].l > 0 for _,coeff,*_ in atoms) == 5
    assert sum(coeff[3].u < 0 for _,coeff,*_ in atoms) == 5
    print("Ten distinct preparations with ten rank-two PSD effects certified for 0 <= epsilon <= 10^-8.")


if __name__ == "__main__":
    import sys
    (refine_center if "--refine-center" in sys.argv else certify)()
