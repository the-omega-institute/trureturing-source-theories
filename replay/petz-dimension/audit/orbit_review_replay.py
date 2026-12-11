from flint import arb, arb_mat, acb_mat, fmpq, fmpq_mat, ctx
ctx.prec=192

def tr(A):return sum(A[i,i] for i in range(A.nrows()))
def eye(n):return fmpq_mat([[int(i==j) for j in range(n)] for i in range(n)])
def blockdiag(ms):
 n=sum(m.nrows() for m in ms); out=fmpq_mat(n,n); k=0
 for m in ms:
  for i in range(m.nrows()):
   for j in range(m.ncols()):out[k+i,k+j]=m[i,j]
  k+=m.nrows()
 return out

def kron(A,B):
 return fmpq_mat([[A[i//B.nrows(),j//B.ncols()]*B[i%B.nrows(),j%B.ncols()] for j in range(A.ncols()*B.ncols())] for i in range(A.nrows()*B.nrows())])
T=fmpq_mat([[-2,-1,3],[-3,-4,1],[-3,-3,2]])
Z=(T*T.transpose()+2*eye(3))/68
S=fmpq_mat([[fmpq(8,17),0],[0,fmpq(15,17)]])
O=S*S
Us=[eye(2),fmpq_mat([[20,21],[-21,20]])/29,fmpq_mat([[5,12],[12,-5]])/13]
assert all(U*U.transpose()==eye(2) for U in Us)
W=blockdiag(Us)
rho=W*kron(Z,O)*W.transpose()
P=fmpq_mat([[sum(rho[2*i+a,2*j+a] for a in range(2)) for j in range(3)] for i in range(3)])
Mr=blockdiag([U*S*U.transpose() for U in Us]); M=Mr*Mr; B=M/3
Y=Mr*kron(P,eye(2))*Mr
assert rho*M==M*rho
assert tr(rho)==tr(B)==tr(P)==tr(Y)==1
assert B==W*kron(eye(3)/3,O)*W.transpose()

def log_spectral(X):
 X=acb_mat(arb_mat(X)); n=X.nrows()
 E=X.eig(algorithm='rump')
 assert all(e.real>0 for e in E)
 assert all(not E[i].overlaps(E[j]) for i in range(n) for j in range(i))
 I=acb_mat([[int(i==j) for j in range(n)] for i in range(n)])
 L=acb_mat(n,n)
 for i,e in enumerate(E):
  proj=I
  for j,ej in enumerate(E):
   if i!=j:proj=proj*(X-ej*I)/(e-ej)
  L+=e.log()*proj
 return L
LP=log_spectral(P); LY=log_spectral(Y)
LB=acb_mat(6,6)
for i,U in enumerate(Us):
 D=arb_mat([[arb(O[0,0]).log(),0],[0,arb(O[1,1]).log()]])
 blk=acb_mat(arb_mat(U)*D*arb_mat(U.transpose()))
 for a in range(2):
  for b in range(2):LB[2*i+a,2*i+b]=blk[a,b]-(arb(3).log() if a==b else 0)
gap=tr(acb_mat(arb_mat(rho))*(LB-LY))+tr(acb_mat(arb_mat(P))*LP)+arb(3).log()
assert gap.real>arb(fmpq(349,100000)) and gap.real<arb(fmpq(351,100000))
assert gap.imag.contains(0)
print('Exact original-frame reconstruction and commutation checks passed.')
print('Independent Lagrange spectral-projector enclosure:',gap)
print('Contained in rational decimal interval [0.003500049205971701523442636858948443577879007804, 0.003500049205971701523442636858948443577879007805]:',gap.real>arb('0.003500049205971701523442636858948443577879007804') and gap.real<arb('0.003500049205971701523442636858948443577879007805'))
