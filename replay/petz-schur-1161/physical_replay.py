"""Independent finite physical checks (mpmath); diagnostics, not a proof.

Recompute all square roots after compression. No triangular substitute is
used for a finite-t Petz return. Logarithms and inverse roots use supports.
"""
import json
import mpmath as mp

mp.mp.dps = 140
EPS = mp.mpf('1e-70')


def adj(a):
    return a.transpose_conj()


def tr(a):
    return mp.re(sum(a[i,i] for i in range(a.rows)))


def fn(a, f):
    values, vectors = mp.eighe((a+adj(a))/2)
    return vectors*mp.diag([f(mp.re(x)) for x in values])*adj(vectors)


def root(a):
    return fn(a, lambda x: mp.sqrt(max(0,x)))


def logpos(a):
    return fn(a, mp.log)


def entropy(a):
    vals, _ = mp.eighe((a+adj(a))/2)
    return -sum(x*mp.log(x) for x in vals if x>EPS)


def tn(a):
    vals, _ = mp.eighe((a+adj(a))/2)
    return sum(abs(x) for x in vals)


def kron(a,b):
    return mp.matrix([[a[i//b.rows,j//b.cols]*b[i%b.rows,j%b.cols]
                       for j in range(a.cols*b.cols)] for i in range(a.rows*b.rows)])


def block(a,i,j,n):
    return a[i*n:(i+1)*n,j*n:(j+1)*n]


def assemble(rows):
    n, d = rows[0][0].rows, len(rows)
    out = mp.zeros(n*d)
    for i in range(d):
        for j in range(d):
            out[i*n:(i+1)*n,j*n:(j+1)*n]=rows[i][j]
    return out


def marginal(a,d):
    n=a.rows//d
    return mp.matrix([[sum(block(a,i,j,n)[k,k] for k in range(n))
                       for j in range(d)] for i in range(d)])


def cholesky_blocks(m,d):
    n=m.rows//d
    ell=[[mp.zeros(n) for j in range(d)] for i in range(d)]
    pivots=[]
    for i in range(d):
        s=block(m,i,i,n)-sum((adj(ell[k][i])*ell[k][i] for k in range(i)),mp.zeros(n))
        pivots.append(s)
        ell[i][i]=root(s)
        for j in range(i+1,d):
            ell[i][j]=ell[i][i]**-1*(block(m,i,j,n)-sum(
                (adj(ell[k][i])*ell[k][j] for k in range(i)),mp.zeros(n)))
    return assemble(ell),pivots


def actual(m,alphas,rho,t):
    d=len(alphas); n=m.rows//d
    dilation=kron(mp.diag([t**a for a in alphas]),mp.eye(n))
    un=dilation*m*dilation
    sigma=un/tr(un); q=marginal(sigma,d); p=marginal(rho,d)
    qinv=fn(q,lambda x: 1/mp.sqrt(x))
    z=root(sigma)
    y=z*kron(qinv*p*qinv,mp.eye(n))*z
    delta=-entropy(rho)-tr(rho*logpos(sigma))+entropy(p)+tr(p*logpos(q))
    assert abs(tr(y)-1)<EPS, str(tr(y)-1)
    return y,delta,q,un


def mixed_source(d,n,p):
    # Dense complex correlated full-rank source, then exact marginal whitening.
    size=d*n
    g=mp.matrix([[mp.mpc(((i+2)*(j+3)+i*j)%13-6,(i+3*j)%7-3)
                  for j in range(size)] for i in range(size)])+size*mp.eye(size)
    rho=g*adj(g); rho=rho/tr(rho)
    r=marginal(rho,d)
    w=kron(root(p)*fn(r,lambda x:1/mp.sqrt(x)),mp.eye(n))
    rho=w*rho*adj(w)
    assert mp.norm(marginal(rho,d)-p)<EPS
    return rho


def many_scale():
    d,n=3,3
    blocks=[[mp.zeros(n) for j in range(d)] for i in range(d)]
    for i in range(d):
        blocks[i][i]=mp.diag([mp.mpf(2+i)+mp.mpf(k+1)/7 for k in range(n)])
        for j in range(i+1,d):
            b=mp.matrix([[mp.mpc((i+j+k+2*l)%5-2,(k-l)*(i+1))/40
                          for l in range(n)] for k in range(n)])
            b-=mp.eye(n)*sum(b[k,k] for k in range(n))/n
            blocks[i][j]=b; blocks[j][i]=adj(b)
    m=assemble(blocks); ell,pivots=cholesky_blocks(m,d)
    assert mp.norm(adj(ell)*ell-m)<EPS
    a=[tr(blocks[i][i]) for i in range(d)]
    result=[]
    for populations in [[mp.mpf(1)/5,mp.mpf(3)/10,mp.mpf(1)/2],[mp.mpf(2)/5,0,mp.mpf(3)/5]]:
        p=mp.diag(populations); rho=mixed_source(d,n,p)
        ylim=ell*kron(mp.diag([populations[i]/a[i] for i in range(d)]),mp.eye(n))*adj(ell)
        conditional=assemble([[logpos(pivots[i]/a[i]) if i==j else mp.zeros(n)
                              for j in range(d)] for i in range(d)])
        dl=-entropy(rho)+entropy(p)-tr(rho*conditional)
        omega=assemble([[populations[i]*pivots[i]/a[i] if i==j else mp.zeros(n)
                        for j in range(d)] for i in range(d)])
        eta=-mp.log(tr(omega)); e=tn(rho-ylim)
        assert e<=mp.sqrt(2*(dl-eta))+2*mp.sqrt(1-mp.exp(-eta))+EPS
        assert e*e<6*dl
        if dl<=1:
            assert e*e<=(6-dl/3)*dl+EPS
        finite=[]
        alphas=[0,1,mp.mpf(5)/2]
        for t in [mp.mpf('1e-3'),mp.mpf('1e-6')]:
            y,delta,q,un=actual(m,alphas,rho,t)
            expected=mp.diag([a[i]*t**(2*alphas[i]) for i in range(d)])
            expected=expected/tr(expected)
            assert mp.norm(q-expected)<EPS
            expectedlog=assemble([[2*alphas[i]*mp.log(t)*mp.eye(n)+logpos(pivots[i])
                                  if i==j else mp.zeros(n) for j in range(d)] for i in range(d)])
            finite.append(dict(t=str(t),return_error=str(tn(y-ylim)),
                               loss_error=str(abs(delta-dl)),log_error=str(mp.norm(logpos(un)-expectedlog))))
        assert mp.mpf(finite[-1]['return_error'])<mp.mpf(finite[0]['return_error'])/100
        result.append(dict(populations=[str(x) for x in populations],limit_loss=str(dl),limit_error=str(e),finite=finite))
    result.append(dict(finite_certificate=finite_certificate(m,mixed_source(d,n,mp.diag([mp.mpf(1)/5,mp.mpf(3)/10,mp.mpf(1)/2])))))
    return result


def finite_certificate(m,rho):
    d=3; n=3
    sigma=m/tr(m); q=marginal(sigma,d); p=marginal(rho,d)
    z=root(sigma); logs=logpos(sigma)
    pi=assemble([[block(rho,i,i,n) if i==j else mp.zeros(n) for j in range(d)] for i in range(d)])
    beta=tr((rho-pi)*logs)
    gamma=sum(tr(block(rho,i,i,n)*(2*logpos(block(z,i,i,n))-block(logs,i,i,n))) for i in range(d))
    omega=assemble([[p[i,i]/q[i,i]*block(z,i,i,n)**2 if i==j else mp.zeros(n) for j in range(d)] for i in range(d)])
    eff=-entropy(rho)-tr(rho*logpos(omega))
    yy,delta,_,_=actual(m,[0,0,0],rho,mp.mpf(1))
    assert abs(eff-(delta+beta-gamma))<EPS
    eta=-mp.log(tr(omega))
    assert gamma>=-EPS
    assert tn(rho-yy)<=mp.sqrt(2*(eff-eta))+2*mp.sqrt(1-mp.exp(-eta))+EPS
    return dict(beta=str(beta),gamma=str(gamma),effective_loss=str(eff))


def coherent():
    tau=mp.diag([mp.mpf(2)/5,mp.mpf(3)/5]); s=mp.mpf(3)/5
    a=tau; u=mp.diag([mp.sqrt(mp.mpf(6)/25),-mp.sqrt(mp.mpf(4)/25)])
    b=root(a)*u; schur=s*tau; c=schur+adj(u)*u
    assert abs(tr(b))<EPS and abs(tr(c)-1)<EPS
    m=assemble([[a,b],[adj(b),c]])
    p=mp.matrix([[mp.mpf(1)/3,mp.mpc('0.12','0.08')],[mp.mpc('0.12','-0.08'),mp.mpf(2)/3]])
    rho=mixed_source(2,2,p)
    h=assemble([[root(a),mp.zeros(2)],[adj(b)*root(a)**-1,root(schur)]])
    y=adj(h)*kron(p,mp.eye(2))*h
    product=kron(p,tau)
    d=-p[1,1]*mp.log(s)
    delta=-entropy(rho)-tr(rho*logpos(product))+d
    assert tn(rho-y)<=mp.sqrt(2*(delta-d))+2*mp.sqrt(1-mp.exp(-d))+EPS
    amp0=kron(mp.eye(2),root(tau))*kron(root(p),mp.eye(2))
    amp1=adj(h)*kron(root(p),mp.eye(2))
    overlap=tr(adj(amp0)*amp1)
    assert abs(overlap-(p[0,0]+p[1,1]*mp.sqrt(s)))<EPS
    yy,dd,_,_=actual(m,[0,1],rho,mp.mpf('1e-10'))
    return dict(overlap=str(overlap),loss=str(delta),finite_loss_error=str(abs(dd-delta)),finite_return_error=str(tn(yy-y)))


def basis(columns):
    kept=[]
    for v in columns:
        v=mp.matrix(v)
        for w in kept:
            v-=w*(adj(w)*v)[0]
        if mp.norm(v)>mp.mpf('1e-50'):
            kept.append(v/mp.norm(v))
    out=mp.matrix(kept[0].rows,len(kept))
    for j,v in enumerate(kept):
        out[:,j]=v
    return out


def compression():
    n=12; p=mp.diag([mp.mpf(2)/5,mp.mpf(3)/5])
    a=mp.diag([mp.mpf(k+1)/78 for k in range(n)])
    s=mp.diag([mp.mpf(12-k)/130 for k in range(n)])
    b=mp.matrix([[mp.mpc((i+2*j)%5-2,(2*i-j)%3-1)/300 for j in range(n)] for i in range(n)])
    b-=mp.eye(n)*sum(b[i,i] for i in range(n))/n
    c=s+adj(b)*(a**-1)*b; aa,cc=tr(a),tr(c)
    m=assemble([[a,b],[adj(b),c]])
    v=mp.zeros(2*n,1); v[0]=mp.sqrt(p[0,0]); v[n+1]=mp.sqrt(p[1,1]); rho=v*adj(v)
    h=assemble([[root(a/aa),mp.zeros(n)],[adj(b)*root(a)**-1/mp.sqrt(cc),root(s/cc)]])
    y=adj(h)*kron(p,mp.eye(n))*h
    values,vectors=mp.eighe(rho-y)
    fs=[vectors[:,j] for j,x in enumerate(values) if x>EPS]
    assert len(fs)==1
    tau0=mp.mpf('0.15'); columns=[mp.eye(n)[:,0],mp.eye(n)[:,1]]
    columns += [root(a)**-1*f[:n,:] for f in fs]
    for op,extra in [(a/aa,False),(s/cc,True)]:
        vals,vecs=mp.eighe(op)
        for j,x in enumerate(vals):
            if x>=tau0:
                columns.append(vecs[:,j])
                if extra: columns.append(a**-1*b*vecs[:,j])
    inc=basis(columns); k=inc.cols
    assert k<n
    ak,bk,ck=adj(inc)*a*inc,adj(inc)*b*inc,adj(inc)*c*inc
    sk=ck-adj(bk)*ak**-1*bk
    va=root(a)*inc*root(ak)**-1; vs=root(s)*inc*root(sk)**-1
    vv=mp.zeros(2*n,2*k)
    vv[:n,:k]=va; vv[n:,k:]=vs
    joint=kron(mp.eye(2),inc)
    hk=assemble([[root(ak/aa),mp.zeros(k)],[adj(bk)*root(ak)**-1/mp.sqrt(cc),root(sk/cc)]])
    tt=kron(root(p),mp.eye(n))*h; tk=kron(root(p),mp.eye(k))*hk
    f=fs[0]; assert mp.norm(tk*adj(vv)*f-adj(joint)*tt*f)<EPS
    effect=adj(vv)*f*adj(f)*vv
    yk=adj(hk)*kron(p,mp.eye(k))*hk
    assert tr(effect*yk)<=tr(f*adj(f)*y)+EPS
    def channel(x):
        out=mp.zeros(2*(k+1))
        for i in range(2):
            for j in range(2):
                old=block(x,i,j,n); kept=adj(inc)*old*inc
                out[i*(k+1):i*(k+1)+k,j*(k+1):j*(k+1)+k]=kept
                out[i*(k+1)+k,j*(k+1)+k]=sum(old[l,l] for l in range(n))-sum(kept[l,l] for l in range(k))
        return out
    mout,rout=channel(m),channel(rho)
    assert mp.norm(marginal(mout,2)-marginal(m,2))<EPS
    assert mp.norm(marginal(rout,2)-p)<EPS
    ys,delta,_,_=actual(m,[0,1],rho,mp.mpf('1e-6'))
    yo,dout,_,_=actual(mout,[0,1],rout,mp.mpf('1e-6'))
    assert dout<=delta+EPS
    return dict(input_environment=n,output_environment=k+1,rank_positive_cut=len(fs),
                compressed_bridge_trace=str(sum(bk[i,i] for i in range(k))),
                amplitude_identity_error=str(mp.norm(tk*adj(vv)*f-adj(joint)*tt*f)),
                finite_input_loss=str(delta),finite_output_loss=str(dout))


if __name__=='__main__':
    print(json.dumps(dict(many_scale=many_scale(),coherent=coherent(),compression=compression()),indent=2))
