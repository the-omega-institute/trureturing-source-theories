"""Exact all-candidate physical-step certificate, importing no other checker."""
from exact_native import *
from pathlib import Path
import json
assert __debug__
src=json.loads(Path('replay-result.json').read_text())
def field(x):return K(F(x[0]),F(x[1]))
t,r,b,v,ell=(field(src['parameters'][k]) for k in ('t','r','b','v','ell'))
d=t-r;e=b-v;c=3*b-2;h=1-d-e;W=c+h
mats={'R':R,'X+':matrix(t,r),'Y+':matrix(b,v,swap=True),'Y-':matrix(b,v,1,True)}
# affine a*z+b represented by exact K coefficients
z=(O,Z)
def const(x):return (Z,K.of(x))
def add(x,y):return (x[0]+y[0],x[1]+y[1])
def val(x,z0):return x[0]*z0+x[1]
def phase(x,y):return (const(0),x,y)
P=[('Y-',add(z,const(d)),add(z,const(b-1)),(1-b)/3),
   ('Y+',add(z,const(d)),add(z,const(2*b-1)),-b/3),
   ('X+',const(1),add(z,const(2*b-1)),-t/3),
   ('Y-',const(1),add(z,const(c)),(1-b)/3),
   ('X+',add(z,const(c+d)),add(z,const(c)),-t/3)]
M=[('Y+',add(z,const(d)),const(1),-b/3),
   ('Y-',add(z,const(d)),add(z,const(-h)),(1-b)/3),
   ('X+',add(z,const(d-h)),add(z,const(-h)),-t/3),
   ('X+',add(z,const(d-h)),add(z,const(-h)),-t/3),
   ('X+',add(z,const(d-h)),add(z,const(-h)),-t/3)]
cert=[]
for name,steps,lo,hi in [('P',P,ell,ell+h),('M',M,ell+h,ell+W)]:
 current=phase(add(z,const(d)),z);acc=Z;rows=[]
 for label,x,y,g in steps:
  target=phase(x,y)
  for physical_label,out,gain in [(label,target,g),('R',target,Z)]:
   mat=mats[physical_label];expected=tuple(add(a,const(gain)) for a in out)
   cols=[]
   for j in range(3):
    candidates=[add(current[i],const(mat[i][j])) for i in range(3)]
    attaining=[i for i,a in enumerate(candidates) if a==expected[j]]
    assert attaining,(name,physical_label,j,candidates,expected[j])
    slacks=[[val(a,endpoint)-val(expected[j],endpoint) for endpoint in (lo,hi)] for a in candidates]
    assert all(x>=0 for pair in slacks for x in pair)
    # This also verifies both cut contacts as actual finite-row minima.
    for endpoint in (lo,hi):assert min(val(a,endpoint) for a in candidates)==val(expected[j],endpoint)
    cols.append(dict(candidates=candidates,expected_minimum=expected[j],attaining_predecessors=attaining,endpoint_slacks=slacks))
   acc+=gain
   rows.append(dict(physical_label=physical_label,input_normalized_row=current,columns=cols,scalar_increment=gain,output_normalized_row=out,accumulated_scalar=acc))
   current=out
  # R preserved the entire normalized square row and added zero.
 assert acc==((2-3*b-2*t)/3 if name=='P' else (1-2*b-3*t)/3)
 cert.append(dict(name=name,closed_interval=[lo,hi],physical_steps=rows))
Path('transition-certificate.json').write_text(json.dumps(field_json(cert),indent=2)+'\n')
print('PASS: 20 original physical steps, 60 endpoint minima, 180 candidate affine slacks')
print('PASS: both closed endpoints, local Y permutation, every scalar normalization')
