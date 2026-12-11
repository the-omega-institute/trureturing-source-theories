from dataclasses import dataclass
from fractions import Fraction
from functools import total_ordering
from itertools import product
from pathlib import Path
import json
from exact_search import native, NAMES
CYCLE=tuple("Y"+s for s in "+---+----+---+----+----")

Q2=native.Q2
FIXTURE=(native.t,native.r,Q2(Fraction(18,23)-Fraction(1,100000)),native.v)

@total_ordering
@dataclass(frozen=True)
class Affine:
    coeff: tuple
    @staticmethod
    def cast(value):
        return value if isinstance(value,Affine) else Affine((Fraction(value),0,0,0,0))
    def __add__(self, other):
        return Affine(tuple(x+y for x,y in zip(self.coeff,Affine.cast(other).coeff)))
    __radd__=__add__
    def __neg__(self):
        return Affine(tuple(-x for x in self.coeff))
    def __sub__(self, other):
        return self+-Affine.cast(other)
    def __rsub__(self, other):
        return Affine.cast(other)+-self
    def __mul__(self, other):
        return Affine(tuple(x*other for x in self.coeff))
    __rmul__=__mul__
    def __truediv__(self, other):
        return self*Fraction(1,other)
    def __lt__(self, other):
        return self.value()<Affine.cast(other).value()
    def value(self):
        return self.coeff[0]+sum(x*y for x,y in zip(self.coeff[1:],FIXTURE))
    def identity(self):
        return not any(self.coeff)
    def lin_norm(self):
        return sum(map(abs,self.coeff[1:]))
    def text(self):
        return " + ".join(f"({x}){y}" for x,y in zip(self.coeff,("","t","r","b","v")) if x) or "0"

T,R,B,V=[Affine(tuple(Fraction(i==j) for i in range(5))) for j in range(1,5)]
Z=Affine.cast(0)
RETURN=((0,1,1),(0,0,1),(0,1,0))
BRANCH=[]

def select(values, recorded):
    chosen=min(values)
    if recorded is not None:
        recorded.extend(x-chosen for x in values)
    return chosen

def literal(label):
    y=label[0]=="Y"
    theta,toll=(B,V) if y else (T,R)
    minus=label[1]=="-"
    a=theta-int(minus)
    # 0<theta<1 fixes the corresponding min/max branches in the literal C matrix.
    base=((0,1 if minus else 1-a,1),(a if minus else 0,0,1),(0,-toll,0))
    sh=(-a/3,2*a/3,-a/3)
    perm=(0,2,1) if y else (0,1,2)
    return tuple(tuple(base[i][j]+sh[j] for j in perm) for i in perm)

MATRICES={label:literal(label) for label in NAMES}

def native_upper_options(label, column, source):
    A=MATRICES[label]
    return tuple(A[source][k]+RETURN[k][l]+column[l] for k,l in product(range(3),repeat=2))

def forward(row,label,recorded):
    A=MATRICES[label]
    return tuple(select(tuple(row[i]+A[i][k]+RETURN[k][j] for i,k in product(range(3),repeat=2)),recorded)
                 for j in range(3))

row=(Z,Affine.cast(1),Z)
current=row
for label in CYCLE:
    current=forward(current,label,BRANCH)
rho=current[0]/len(CYCLE)
assert (rho-(2*B/3-Fraction(12,23))).identity()
assert all((a-b-rho*len(CYCLE)).identity() for a,b in zip(current,row))
print('pair rate:', rho.text())
print('cycle branch comparisons',len(BRANCH))

def column_witness(word):
    col=(Z,Z,Z)
    for label in reversed(word):
        col=tuple(min(native_upper_options(label,col,i))-rho for i in range(3))
    return col

words=[tuple(w) for w in json.loads(Path(__file__).with_name("candidate_columns.json").read_text())]
columns=[column_witness(w) for w in words]
def robust(f):
    return f.identity() or f.value()>0

bad=[]
tables=[]
strict_constraints=[]
for index,column in enumerate(columns):
    for label in NAMES:
        assigned=False
        for j,dominator in enumerate(columns):
            winner=[]
            for source in range(3):
                options=native_upper_options(label,column,source)
                slack=[rho+dominator[source]-cost for cost in options]
                match=next(((path,f) for path,f in enumerate(slack) if robust(f)),None)
                if match is None:
                    break
                winner.append(match)
            if len(winner)==3:
                tables.append((index,label,j,[(p//3,p%3) for p,_ in winner]))
                strict_constraints.extend(f for _,f in winner)
                assigned=True
                break
        if not assigned:
            bad.append((index,label))
print('nonrobust cycle comparisons:', [s.text() for s in BRANCH if not robust(s)])
print('nonrobust column comparisons:',bad)
if not bad and all(map(robust,BRANCH)):
    epsilon=Fraction(1,10**7)
    D,E=T-R,B-V
    C,H=3*B-2,1-D-E
    W=C+H
    ell=Affine.cast(Fraction(1,3))
    chamber=[R,T-R,1-T,V,D-V,B-D,1-B,C,H,ell,
             ell-(1-B),ell-(1-2*T+R),ell-(2-2*B-D),
             2-2*B-V-ell-H,3-3*B-D-ell-H,1-D-ell-W,
             1-B-D+V,1-(1-B+D+T),1-B+D+T-B-V,2*B-1-T,
             2*T-C,2*B-1-ell,ell+W-(2*B-1)]
    assert all(s.value() > s.lin_norm()*epsilon for s in chamber)
    slack=BRANCH+strict_constraints+[T,1-T,R,1-R,B,1-B,V,1-V,rho+1,-rho]
    def admissible_minimum(s):
        cb=s.coeff[3]
        selected_b=Fraction(18,23)-Fraction(2,100000) if cb>=0 else Fraction(18,23)
        return s.value()+cb*(selected_b-FIXTURE[2])-epsilon*sum(abs(s.coeff[i]) for i in (1,2,4))
    failures=[s.text() for s in slack+chamber if admissible_minimum(s)<0]
    print('failed constraints on closed lower slab',failures)
    assert not failures
    print('PASS: parameter box radius',epsilon,'with',len(tables),'affine exact dominances')
    out={'pair_rate':rho.text(),'cycle':CYCLE,'radius':str(epsilon),
         'columns':[[str(x) for x in c.coeff] for col in columns for c in col],
         'witnesses':tables}
    Path(__file__).with_name('affine_certificate.json').write_text(json.dumps(out,indent=2)+'\n')
