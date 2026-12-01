import itertools
import mpmath as mp

mp.mp.dps = 55
I = mp.j
Q = lambda n, d=1: mp.mpf(n)/d

def unit(n, i, j):
    a = mp.matrix(n)
    a[i, j] = 1
    return a

def tensor(a, b):
    return mp.matrix([[a[i//b.rows,j//b.cols]*b[i%b.rows,j%b.cols]
                       for j in range(a.cols*b.cols)] for i in range(a.rows*b.rows)])

def product(*args):
    result = mp.eye(1)
    for a in args:
        result = tensor(result, a)
    return result

def z(sign):
    return mp.diag([1, sign])

def trace(a):
    return sum(a[i,i] for i in range(a.rows))

def spectral(s, fn):
    ev, U = mp.eighe(s)
    return U * mp.diag([fn(x) for x in ev]) * U.H

def gibbs(t):
    return mp.diag([Q(1,1+t**3), Q(t**3,1+t**3)])

def mode(s, d, t, j):
    g = mp.diag([d[k,k]**Q(1,6) for k in range(d.rows)])
    y = spectral(s, lambda x: x**Q(1,3))
    x = g**-1 * y * g**-1
    def dissipator(u):
        support = u.H*u
        return (support*x + x*support)/2 - u.H*x*u
    generator = 2*(dissipator(j) + t**3*dissipator(j.H))/(1+t**3)
    return mp.re(Q(9,8)*trace(y*y*g*generator*g))

def rel(s, d):
    return sum(x*mp.log(x) for x in mp.eighe(s, eigvals_only=True)) \
           - sum(mp.re(s[k,k])*mp.log(d[k,k]) for k in range(s.rows))

def show(*args):
    print(*(mp.nstr(x, 17) for x in args))

q = Q(7,20)
alpha = 255/(1456*mp.log(2))
e = unit(2,0,1)
E = lambda i,j: unit(4,i,j)
s0 = mp.eye(4)/4 + (E(0,3)+E(3,0))/40
s1 = mp.eye(4)/4 + (I*(E(1,2)-E(2,1))+E(0,1)+E(1,0))/40
a0, a1, c = q*s0, (1-q)*s1, (I*E(0,3)+E(1,0)+E(3,2)/2)/100
rho, P = mp.matrix(8), mp.matrix(8)
rho[:4,:4], rho[4:,4:], rho[:4,4:], rho[4:,:4] = a0,a1,c,c.H
P[:4,:4], P[4:,4:] = a0,a1
D_B = tensor(gibbs(2),gibbs(16))
D = tensor(gibbs(16),D_B)
active_jump = tensor(e,mp.eye(4))
active = mode(rho,D,16,active_jump)
h = rel(rho,D)-rel(P,D)
k = q*mp.log(q*4097)+(1-q)*mp.log((1-q)*4097/4096)
root = spectral(rho, mp.sqrt)
v = mp.re(trace(root[:4,4:]*root[4:,:4]))
show('alpha, lambda_min, ||C||, v, H, k, E_selected, remainder',
     alpha,min(mp.eighe(rho,eigvals_only=True)),
     mp.sqrt(max(mp.eighe(c.H*c,eigvals_only=True))),v,h,k,active,active-alpha*(k+h))
commutator = a0*c*c.H-c*c.H*a0
show('commutator largest absolute entry',max(abs(entry) for entry in commutator))
assert all(s[0,0]+s[2,2]==Q(1,2) for s in (s0,s1))
floor = Q(9,8*4097)+Q(1,100000)
for aw, ac, wc in itertools.product((1,-1),repeat=3):
    warm = product(z(aw),e,mp.eye(2))
    cold = product(z(ac),z(wc),e)
    eb = mode(rho,D,2,warm)+mode(rho,D,16,cold)
    pb = mode(P,D,2,warm)+mode(P,D,16,cold)
    defs = [mode(s,D_B,2,tensor(e,mp.eye(2))) + mode(s,D_B,16,tensor(z(wc),e))
            - alpha*rel(s,D_B) for s in (s0,s1)]
    cb = q*defs[0]+(1-q)*defs[1]
    j = eb-pb
    deficit = active+eb-alpha*rel(rho,D)
    assert abs(deficit-cb-j-active+alpha*(k+h)) < mp.mpf('1e-48')
    assert min(defs) > Q(1,100000) and j >= 0 and deficit > floor
    show((aw,ac,wc),defs[0],defs[1],cb,j,deficit)


# One-spin fixed-marginal comparison with a faithful inert factor.
d = gibbs(16)
tau = gibbs(2)
D = tensor(d,tau)
jump = tensor(e,mp.eye(2))
for epsilon in (Q(1,10),Q(1,100),Q(1,1000)):
    off = epsilon*mp.sqrt(D[0,0]*D[3,3])
    perturbed = D + off*(unit(4,0,3)+unit(4,3,0))
    entropy = rel(perturbed,D)
    energy = mode(perturbed,D,16,jump)
    assert energy-alpha*entropy < 0
    show(epsilon,energy/entropy,energy-alpha*entropy)
