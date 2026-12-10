#!/usr/bin/env python3
"""Exact Bernstein replay of the uniform desingularized Schur matrix.
Based on the unchanged published exact rank-expansion replay.
"""
from pathlib import Path
import hashlib,json,sys,time
from fractions import Fraction as F
from published_replay import (I,P,ROWS,SCALE,rank_fast,wedges,determinant,
                              orientation_bound,children,algebra_check)
from exact_scalars import scalars,HERE

# N is a*M with a*g_plus/minus removed from the cross diagonal and
# the two cross rows/columns divided by sqrt(v). Its exact continuous
# extension to v=0 uses cross factors sqrt(u), not sqrt(u*v).
def coefficients(rlo,rhi,elo,ehi,ulo=F(0),uhi=F(1)):
 U=P([I(ulo),I(uhi-ulo)]); V=1-U; UV=U*V
 r,A,B,bp,bm,x,y,h,gamma,p,q=scalars(rlo,rhi,elo,ehi)
 a=P(B)+U*r; reserve=V*(2*B*r)
 T=[[P(0) for _ in ROWS] for _ in ROWS]
 T[0][0]=a*(bp-4*h*A*B)+reserve
 T[3][3]=a*(bm-4*h*A*B)+reserve
 T[1][1]=T[2][2]=P(2*B*r)
 T[0][3]=T[3][0]=a*(4*h*A*B)
 f,g,rr,fg,fr,gr,fgr=wedges(A,B,r,a,U,V,p,q,gamma)
 d=a*a+UV*gamma
 pos=determinant(T)+rank_fast(T,f,U)*(4*x)+rank_fast(T,g,U)*(4*y)+rank_fast(T,fg,U)*(16*x*y)
 neg=rank_fast(T,rr,U)+rank_fast(T,fr,U)*(4*x)+rank_fast(T,gr,U)*(4*y)+rank_fast(T,fgr,U)*(16*x*y)
 cleared=d*pos-a*neg*(4*h)
 assert len(cleared.c)<=9
 return cleared.c

DOMAIN=(F(11,20),F(13,20),F(0),F(2),F(0),F(1))
CERT=HERE/'deflated-certificate.json'

def choose_axis(b):
 if b[5]-b[4]>F(1,8): return 2
 return 0 if (b[1]-b[0])*20>b[3]-b[2] else 1

def generate():
 stack=[(DOMAIN,0)]; tree=[]; leaves=0; tried=0; maxdepth=0
 margin=SCALE; orient=0; odepth=0; start=time.monotonic()
 while stack:
  b,depth=stack.pop(); tried+=1
  out=orientation_bound(coefficients(*b),3)
  if out:
   leaves+=1;tree.append('0');maxdepth=max(maxdepth,depth)
   margin=min(margin,out[0]);orient+=out[1];odepth=max(odepth,out[2])
  else:
   axis=choose_axis(b);tree.append(str(axis+1));assert depth<54,('subdivision limit',b)
   l,r=children(b,axis);stack.extend(((r,depth+1),(l,depth+1)))
  if tried%2000==0:print('evaluations',tried,'leaves',leaves,'pending',len(stack),'elapsed',round(time.monotonic()-start,2),flush=True)
 cert={'status':'PASS','source_pin':'ed02d70776e2339770bc308f4013072d01cbc2f5','bits':160,
       'domain':list(map(str,DOMAIN)),'polynomial':'d det N','degree_bound':8,
       'tree':''.join(tree),'boxes':leaves,'evaluations':tried,'max_depth':maxdepth,
       'bernstein_leaves':orient,'bernstein_maxdepth':odepth,
       'determinant_lower_numerator':str(margin),'denominator':str(SCALE)}
 CERT.write_text(json.dumps(cert,indent=2)+'\n')
 print(json.dumps({k:v for k,v in cert.items() if k!='tree'},indent=2),flush=True)
 print('elapsed seconds',round(time.monotonic()-start,3),flush=True)

def verify():
 cert=json.loads(CERT.read_text());assert cert['status']=='PASS'
 assert cert['source_pin']=='ed02d70776e2339770bc308f4013072d01cbc2f5'
 assert cert['bits']==160 and cert['denominator']==str(SCALE)
 assert cert['domain']==list(map(str,DOMAIN))
 assert cert['polynomial']=='d det N' and cert['degree_bound']==8
 stack=[(DOMAIN,0)];leaves=0;margin=SCALE;maxdepth=0;orient=0;odepth=0
 for code in cert['tree']:
  assert stack,'extra tree code'
  b,depth=stack.pop()
  if code=='0':
   out=orientation_bound(coefficients(*b),3);assert out is not None,('failed leaf',b)
   margin=min(margin,out[0]);leaves+=1;maxdepth=max(maxdepth,depth)
   orient+=out[1];odepth=max(odepth,out[2])
  else:
   assert code in '123';l,r=children(b,int(code)-1);stack.extend(((r,depth+1),(l,depth+1)))
 assert not stack,'incomplete domain cover'
 assert leaves==cert['boxes'] and len(cert['tree'])==cert['evaluations']
 assert maxdepth==cert['max_depth'] and margin==int(cert['determinant_lower_numerator']) and margin>0
 assert orient==cert['bernstein_leaves'] and odepth==cert['bernstein_maxdepth']
 mu=F(margin,SCALE)
 assert mu>F(1,1000000) and mu/135<F(7,4320)
 assert F(33,20)+8*F(9,40)*F(13,20)==F(141,50)
 assert 2*(F(33,40)**2+F(9,40)**2)==F(117,80)
 assert F(141,50)+F(117,20)==F(867,100)<9
 assert F(33,40)**2+F(1,4)==F(1489,1600)<1
 assert sum((F(2)**j / __import__('math').factorial(j) for j in range(4)),F(0))==F(19,3)>5
 print('PASS:',leaves,'closed continuous boxes;',orient,'Bernstein leaves; complete cover.')
 print('d det N >=',F(margin,SCALE),flush=True)
 print('r in [11/20,13/20], 0 <= |eta| <= 2, every orientation and phase.')
 print('PASS: exact scalar constants; M >= (v+eta^2)/135000000 I_4.')

if __name__=='__main__':
 if sys.argv[1:]==['--verify']:algebra_check();verify()
 elif sys.argv[1:]==['--probe']:
  for args in [('3/5','601/1000','0','1/100','7/8','1'),('3/5','601/1000','0','1/100','0','1/8'),('3/5','61/100','0','1/10','7/8','1'),('3/5','601/1000','1','101/100','3/8','1/2')]:
   out=orientation_bound(coefficients(*map(F,args)),3);print(args, float(F(out[0],SCALE)) if out else None)
 elif not sys.argv[1:]:generate()
 else:raise SystemExit('usage: deflated_verify.py [--verify | --probe]')
