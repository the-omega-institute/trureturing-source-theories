from affine_verify_below import *
MID=Fraction(18,23)
eps=Fraction(1,10**7)
UPPER=Q2(Fraction(1,2),Fraction(1,5))+eps
LOWER=MID-Fraction(2,100000)
def lower_val(slack, lo, hi):
    b=lo if slack.coeff[3]>=0 else hi
    return slack.value()+slack.coeff[3]*(b-FIXTURE[2])-eps*sum(abs(slack.coeff[i]) for i in (1,2,4))
actual=[]
all_comparisons=[]
for j in range(3):
    row=[None,None,None]
    row[j]=Z
    comparisons=[]
    for k in CYCLE:
        A=MATRICES[k]
        row=[select([row[i]+A[i][l]+RETURN[l][z]
                     for i,l in product(range(3),repeat=2) if row[i] is not None],comparisons)
             for z in range(3)]
    actual.append(row[j])
    all_comparisons.extend(comparisons)
values=[6-23*B/3,6-23*B/3,-12+46*B/3]
assert all((x-y).identity() for x,y in zip(actual,values))
for name,lower,upper in (('left',LOWER,MID),('right',MID,UPPER)):
    failures=[s for s in all_comparisons if lower_val(s,lower,upper)<0]
    print(name,'diagonal competitors if all-zero check',len(all_comparisons),'negative',len(failures))

# Re-select the paths at an interior right-hand point. The left check above
# uses the interior left point. The exact endpoints are checked on both.
import affine_verify_below as exact
left_center=FIXTURE
right_center=(FIXTURE[0],FIXTURE[1],MID+Fraction(1,100000),FIXTURE[3])
def prove_diagonal_at(center, lo, hi):
    exact.FIXTURE=center
    checked=0
    for j in range(3):
        row=[None,None,None]
        row[j]=Z
        comparisons=[]
        for k in CYCLE:
            A=MATRICES[k]
            row=[select([row[i]+A[i][l]+RETURN[l][z]
                         for i,l in product(range(3),repeat=2) if row[i] is not None],comparisons)
                 for z in range(3)]
        assert (row[j]-values[j]).identity()
        for slack in comparisons:
            selected_b=lo if slack.coeff[3]>=0 else hi
            assert slack.value()+slack.coeff[3]*(selected_b-center[2])-eps*sum(abs(slack.coeff[i]) for i in (1,2,4))>=0
        checked+=len(comparisons)
    return checked
for name,ctr,lo,hi in (('left',left_center,LOWER,MID),('right',right_center,MID,UPPER)):
    n=prove_diagonal_at(ctr,lo,hi)
    print(f'PASS: {n} native ${name} diagonal path comparisons with re-selected affine branches')
