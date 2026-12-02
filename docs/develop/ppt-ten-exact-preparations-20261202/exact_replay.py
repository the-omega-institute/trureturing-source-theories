"""Dyadic interval certificate for the ten-outcome endpoint, using exact rational centers."""
from itertools import combinations, combinations_with_replacement
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "ppt-eleven-preparation-20261202"))
from counterexample import input_basis
from replay import DELTA, F, H, I, S, T, Z, Z_FULL, arith, certify_invertible, determinant3, dot, exact_inverse, multiply

from sympy.polys.matrices import DomainMatrix
from sympy import ZZ

import endpoint_data as chart

PAIRS = tuple(combinations_with_replacement(range(5), 2))


def inv_mid(matrix):
    # The interval midpoint of each entry has denominator dividing 2*S.
    common = 2*S
    integer = [[int(x.mid()*common) for x in row] for row in matrix]
    dm = DomainMatrix.from_list(integer, ZZ).to_dense()
    inv, denom = dm.inv_den(method="rref")
    return [[F(int(v)*common, int(denom)) for v in row] for row in inv.to_list()]


def entries(vector):
    return [v.r for v in vector]+[v.i for v in vector]


def setup():
    eye, A, B, direction = input_basis()
    candidates = [eye, A, B, direction]
    # Keep the first additional diagonal candidate. Together with I and A
    # it spans the diagonals, so the other two coordinate projectors are omitted.
    candidates.append([[Z(j == k == 0) for k in range(3)] for j in range(3)])
    # B and Q_in project to independent directions on the 12 entry.
    assert B[1][2].i.l > 0 and direction[1][2].r.u < 0
    for i, j in ((0, 1), (0, 2)):
        for v in (Z(1), Z(0,1)):
            mat = [[Z() for _ in range(3)] for _ in range(3)]
            mat[i][j], mat[j][i] = v, v.conj()
            candidates.append(mat)
    basis = []
    for mat in candidates:
        v = [entry for row in mat for entry in row]
        for prev in basis:
            product = sum((x.conj()*y).r for x,y in zip(prev,v))
            v = [y-product*x for x,y in zip(prev,v)]
        norm2 = sum(x.norm() for x in v)
        assert norm2.l > 0
        norm = norm2.sqrt()
        basis.append([x/norm for x in v])
    assert len(basis) == 9
    basis = [[row[i:i+3] for i in (0,3,6)] for row in basis]
    if hasattr(chart, "INPUT_PERM"):
        basis = basis[:3]+[basis[3+i] for i in chart.INPUT_PERM]

    h = list(H.values())
    hnorm = I(dot(h,h)).sqrt()
    unit = [x/hnorm for x in h]
    u = [x+I(i==0) for i,x in enumerate(unit)]
    rotation = [[I(i==j)-u[i]*u[j]/(1+unit[0]) for j in range(1,5)]+[unit[i]]
                for i in range(5)]
    q, _, _ = arith["witness_data"]()
    r = F(31180,77438)/(1/q-F(388563,77438))
    kernel = []
    h_moments = [sum(H[t]*t**j/DELTA[t] for t in T) for j in range(4)]
    assert h_moments == [0, 0, 0, 0]
    assert all(sum((t*H[t]/2)*t**j/DELTA[t] for t in T) == 0 for j in range(3))
    for t in T:
        p = Z(r/4+F(t*t,100),F(-t,100))/DELTA[t]
        s = Z(1+r*F(t*t,100),F(t,100)*r)/DELTA[t]
        kernel.append([-F(t,10)*(p+s),p,s/2])
    G = multiply(list(zip(*kernel)),rotation)
    for row in G:
        row[-1] = Z()  # This follows from the exact moments of h.
    targets = []
    for output in (eye, A, B):
        flat = [entry for row in output for entry in row]
        targets.append([sum((x.conj()*y).r for x,y in zip([v for row in mat for v in row],flat)) for mat in basis[:3]]+[I()])
    values = []
    direction = []
    for i,j in PAIRS:
        a,b = [v[i] for v in rotation], [v[j] for v in rotation]
        values.append((I(i == j),sum(z*w*F(t*t,100) for z,w,t in zip(a,b,T))-q*sum(a)*sum(b),
                       sum(z*w*t for z,w,t in zip(a,b,T))))
        z = [Z_FULL[t] for t in T]
        direction.append(dot(a,z)*dot(b,z).conj())
    target = [[sum(targets[g][a]*x[g] for g in range(3)) for x in values] for a in range(4)]
    acoord = targets[1]
    return basis,G,target,acoord,direction,r


def evaluate_polynomial(params, data, eps, jacobian=False):
    basis,G,target,acoord,direction,_ = data
    dimension = len(params)
    direction_indices = range(dimension-5,dimension)
    G_basis = [multiply(mat,G) for mat in basis]
    # Split complex coefficients into real and imaginary intervals before
    # introducing parameters, so the same polynomial also supports error bounds.
    G_parts = [[entries([mat[i][j] for i in range(3)]) for j in range(5)]
               for mat in G_basis]
    fifth = [[G_parts[3][j][t]+sum(params[k]*G_parts[a][j][t]
               for k,a in zip(direction_indices,range(4,9))) for t in range(6)]
               for j in range(5)]
    kernel = G_parts[:3]+[fifth]
    compact = G_parts[4:]
    atoms, pos = [], 0
    use_complex = hasattr(chart,"IMAG_COORDS")
    for atom,pivot in enumerate(chart.PIVOTS):
        if atom == 0 and not use_complex:
            assert pivot == 4
            col, prep_indices = [I(j==pivot) for j in range(5)], {}
        else:
            col,prep_indices = [],{}
            for j in range(5):
                if j == pivot:
                    col.append(I(1))
                else:
                    col.append(params[pos])
                    prep_indices[j] = pos
                    pos += 1
        coeff_pos = pos
        coeff = params[pos:pos+4]
        pos += 4
        imag_index = None
        if use_complex:
            imag_index = pos
            pos += 1
        imag = params[imag_index] if imag_index is not None else I()
        atoms.append((col,coeff,prep_indices,coeff_pos,imag,imag_index))
    assert pos == dimension-5

    values, rows = [], []
    for atom,(col,coeff,prep_indices,coeff_pos,_,_) in enumerate(atoms):
        if not atom and not use_complex:
            continue
        image = [[dot([mat[i][test] for i in range(5)],col) for test in range(6)]
                 for mat in kernel]
        vector = [dot(coeff,[t[j] for t in image]) for j in range(6)]
        cols = {j:[sum(coeff[a]*kernel[a][j][t] for a in range(4)) for t in range(6)]
                for j in prep_indices}
        dirs = [[coeff[3]*dot([mat[i][t] for i in range(5)],col) for t in range(6)]
                for mat in compact]
        for test in range(6):
            if test == chart.KERNEL_DROPS[atom-int(not use_complex)]:
                continue
            values.append(vector[test])
            if jacobian:
                row = [I() for _ in range(dimension)]
                for j,pos in prep_indices.items():
                    row[pos] = cols[j][test]
                row[coeff_pos:coeff_pos+4] = [t[test] for t in image]
                row[-5:] = [t[test] for t in dirs]
                rows.append(row)
    for coord in chart.REAL_COORDS:
        a, entry = divmod(coord,15)
        i,j = PAIRS[entry]
        value = -target[a][entry]-eps*acoord[a]*direction[entry].r
        row = [I() for _ in range(dimension)] if jacobian else []
        for col,coeff,prep_indices,coeff_pos,imag,imag_index in atoms:
            product = col[i]*col[j]
            if i==j==4:
                product += eps*eps*imag*imag
            value += coeff[a]*product
            if jacobian:
                row[coeff_pos+a] = product
                if i in prep_indices:
                    row[prep_indices[i]] += coeff[a]*col[j]
                if j in prep_indices:
                    row[prep_indices[j]] += coeff[a]*col[i]
                if i==j==4 and imag_index is not None:
                    row[imag_index] = 2*eps*eps*coeff[a]*imag
        values.append(value)
        if jacobian:
            rows.append(row)
    if use_complex:
        for coord in chart.IMAG_COORDS:
            a,i = divmod(coord,4)
            entry = PAIRS.index((i,4))
            value = acoord[a]*direction[entry].i
            row = [I() for _ in range(dimension)] if jacobian else []
            for col,coeff,prep_indices,coeff_pos,imag,imag_index in atoms:
                value += coeff[a]*col[i]*imag
                if jacobian:
                    row[coeff_pos+a] = col[i]*imag
                    if i in prep_indices:
                        row[prep_indices[i]] = coeff[a]*imag
                    row[imag_index] = coeff[a]*col[i]
            values.append(value)
            if jacobian:
                rows.append(row)
    return values,[[row[j] for j in chart.FREE] for row in rows],atoms


def evaluate(params, data, eps, jacobian=False):
    basis,G,*_ = data
    values,rows,atoms = evaluate_polynomial(params,data,eps,jacobian)
    matrices = basis[:3]+[[[basis[3][i][j]+sum(p*m[i][j] for p,m in zip(params[-5:],basis[4:]))
                            for j in range(3)] for i in range(3)]]
    kernel = [multiply(mat,G) for mat in matrices]
    return values,rows,matrices,atoms,kernel


def certify_support(kernel):
    cols = []
    omitted = sorted(set(range(60))-set(chart.REAL_COORDS))
    for coord in omitted:
        a,entry = divmod(coord,15)
        i,j = PAIRS[entry]
        grid = [[Z() for _ in range(5)] for _ in range(3)]
        for m in range(3):
            grid[m][i] = kernel[a][m][j]
            grid[m][j] = kernel[a][m][i]
        cols.append(entries([value for row in grid for value in row]))
    certify_invertible([[col[row] for col in cols] for row in chart.REAL_KERNEL_ROWS])
    if hasattr(chart,"IMAG_COORDS"):
        omitted = sorted(set(range(16))-set(chart.IMAG_COORDS))
        cols = []
        for coord in omitted:
            a,i = divmod(coord,4)
            cols.append(entries([row[i] for row in kernel[a]]))
        certify_invertible(list(map(list,zip(*cols))))


def certify_effects(matrices,atoms,G,eps):
    for j,(col,coeff,*_) in enumerate(atoms):
        M = [[sum(coeff[a]*matrices[a][m][n] for a in range(4))
              for n in range(3)] for m in range(3)]
        use_complex = hasattr(chart,"IMAG_COORDS")
        if j==0 and not use_complex:
            assert M[0][0].r.l > 0
            assert (M[0][0].r*M[1][1].r-M[0][1].norm()).l > 0
            assert determinant3(M).r.l > 0
        else:
            normal = [dot(row,col) for row in G]
            coeff_drop = entries([Z(0,1)*n for n in normal])[chart.KERNEL_DROPS[j-int(not use_complex)]]
            assert coeff_drop.l*coeff_drop.u > 0
            assert any(M[a][a].r.l>0 and (M[a][a].r*M[b][b].r-M[a][b].norm()).l>0
                       for a,b in combinations(range(3),2))
        assert coeff[3].l*coeff[3].u > 0
    preps = [[Z(v,I(i==4)*eps*atom[4]) for i,v in enumerate(atom[0])] for atom in atoms]
    for col1,col2 in combinations(preps,2):
        assert any((col1[a]*col2[b]-col1[b]*col2[a]).norm().l>0 for a,b in combinations(range(5),2))


def certify_no_local_positive_extension(center, data, radius):
    _,G,_,acoord,direction,r = data
    box = [v+I.box(-2*radius.u,2*radius.u) for v in center]
    _,_,matrices,atoms,_ = evaluate(box,data,I())
    certify_effects(matrices,atoms,G,I())
    for col,*_ in atoms[1:]:
        u = r*dot(G[1],col)+2*dot(G[2],col)
        assert u.r.l*u.r.u > 0
    rows = []
    # The right side is independent of the varying fourth direction because A
    # belongs to the fixed span of the first three input matrices.
    for coord in (0,1,2,3,5,6,7,9,10,11):
        a,i = divmod(coord,4)
        rows.append([coeff[a]*col[i] for col,coeff,*_ in atoms[1:]]+
                    [acoord[a]*direction[PAIRS.index((i,4))].i])
    certify_invertible(rows)
    print("An exact augmented cross-block minor excludes every positive epsilon in the endpoint neighborhood.")


def main():
    data = setup()
    center = [I(F(value)) for value in chart.CENTER.split()]
    if hasattr(chart,"RADIUS"):
        radius = I(F(chart.RADIUS))
        eps = I.box(0,I(F(1,10**8)).u)
    else:
        radius = I(F(1,10**11))
        eps = I()
    box = [value+I.box(-radius.u,radius.u) if j in chart.FREE else value
           for j,value in enumerate(center)]
    value,jac,*_ = evaluate(center,data,I(),True)
    L = inv_mid(jac)
    print("Exact midpoint inverse constructed.",flush=True)
    if eps.u:
        value,*_ = evaluate(center,data,eps)
    _,jac,matrices,atoms,kernel = evaluate(box,data,eps,True)
    offset = max(dot(row,value).abs_units() for row in L)
    errors = multiply(L,jac)
    norm = max(sum((I(i==j)-u).abs_units() for j,u in enumerate(row)) for i,row in enumerate(errors))
    print("Displacement over radius < ", float(F(offset,radius.l)), "and norm < ",float(F(norm,S)),flush=True)
    assert 2*offset < radius.l
    assert 2*norm < S
    certify_support(kernel)
    certify_effects(matrices,atoms,data[1],eps)
    print("All kernel and reconstruction equations, ten distinct lines, and total effect rank 21 certified.")
    if not eps.u:
        certify_no_local_positive_extension(center,data,radius)


if __name__ == "__main__":
    main()
