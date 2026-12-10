#!/usr/bin/env python3
"""Exact scalar enclosures for the full ordinary-Petz gap (1139.5).
Published outward arithmetic, extended by its exact balanced endpoint.
"""
import hashlib
from pathlib import Path
from fractions import Fraction as F
from functools import lru_cache
from published_replay import (I,SCALE,box,log_endpoint,log_interval,mean_interval,
                              exp_interval)
assert __debug__
HERE=Path(__file__).resolve().parent
assert hashlib.sha256((HERE/'published_replay.py').read_bytes()).hexdigest()== '0a48b201cf9fe9f69b58b00cb8eb81912a514935dcf21d36fbe9232d04c2a1ad'
assert hashlib.sha256((HERE/'pinned-source.txt').read_bytes()).hexdigest()== 'e67edebdef43031b91d5a82962b2f1394b65678a40096c8e9be528109bbc7813'

@lru_cache(maxsize=512)
def radial(rlo,rhi):
 r=box(rlo,rhi); A=(1+r)/2; B=(1-r)/2
 lam=log_interval(A/B); m=r/lam
 bp=4*(A-m)/lam; bm=4*(m-B)/lam
 rc=(rlo+rhi)/2; half=(rhi-rlo)/2
 lc=log_endpoint((1+rc)/(1-rc)); mc=rc/lc
 lp=2/(1-r*r); mp=(lam-r*lp)/(lam*lam)
 dbp=4*((F(1,2)-mp)/lam-(A-m)*lp/(lam*lam))
 dbm=4*((mp+F(1,2))/lam-(m-B)*lp/(lam*lam))
 bpc=4*((1+rc)/2-mc)/lc; bmc=4*(mc-(1-rc)/2)/lc
 bpt=bpc+dbp*box(-half,half); bmt=bmc+dbm*box(-half,half)
 bp=I(max(bp.lo,bpt.lo),min(bp.hi,bpt.hi),raw=True)
 bm=I(max(bm.lo,bmt.lo),min(bm.hi,bmt.hi),raw=True)
 return r,A,B,m,bp,bm

@lru_cache(maxsize=512)
def eta(e):
 if e==0: return I(F(1,2)),I(F(1,2))
 ex=exp_interval(I(e))
 xx=box(F(ex.lo,SCALE+ex.lo),F(ex.hi,SCALE+ex.hi))
 return xx,(2*xx-1)/e

@lru_cache(maxsize=1024)
def scalars(rlo,rhi,elo,ehi):
 r,A,B,m,bp,bm=radial(rlo,rhi)
 def at(e):
  xx,hh=eta(e)
  if e==0: return xx,hh,m,m
  return xx,hh,mean_interval(A*xx,B*(1-xx))/hh,mean_interval(B*xx,A*(1-xx))/hh
 xl,hl,npl,nml=at(elo); xh,hh,nph,nmh=at(ehi)
 x=I(xl.lo,xh.hi,raw=True); y=1-x; h=I(hh.lo,hl.hi,raw=True)
 np=I(npl.lo,nph.hi,raw=True); nm=I(nmh.lo,nml.hi,raw=True)
 gamma=1-np-nm; gamma=I(max(0,gamma.lo),min(SCALE,gamma.hi),raw=True)
 root=exp_interval(box(elo,ehi)/2)
 tanh=box(F(root.lo-SCALE,root.lo+SCALE),F(root.hi-SCALE,root.hi+SCALE))
 fp=(1+r*tanh)/2; fm=(1-r*tanh)/2
 return r,A,B,bp,bm,x,y,h,gamma,fp-np,fm-nm

