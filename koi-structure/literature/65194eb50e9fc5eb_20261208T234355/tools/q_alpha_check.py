# Own illustration (not from the papers): Q-alpha correlation for Y = Q (j w)^alpha
import numpy as np
rng=np.random.default_rng(0)
def run(f1,f2,n=50,Q=2e-5,a=0.88,s=0.01,N=4000):
    w=2*np.pi*np.logspace(np.log10(f1),np.log10(f2),n); L=np.log(w)
    # constant proportional noise s on modulus (ln) and phase (rad); joint complex log fit
    A=np.vstack([np.c_[np.ones(n),L],np.c_[np.zeros(n),np.full(n,np.pi/2)]])
    C=np.linalg.inv(A.T@A)*s*s; r=C[0,1]/np.sqrt(C[0,0]*C[1,1])
    y=A@np.array([np.log(Q),a])
    P=np.linalg.lstsq(A,(y[:,None]+s*rng.standard_normal((2*n,N))),rcond=None)[0]
    wr=np.exp(-C[0,1]/C[1,1]) # pivot frequency: ln|Y(w)| uncorrelated with alpha
    print(f"{f1}-{f2} Hz: corr(lnQ,a) analytic {r:.3f}, MC {np.corrcoef(P)[0,1]:.3f}; sd lnQ {C[0,0]**.5:.4f}, sd a {C[1,1]**.5:.5f}; pivot {wr/2/np.pi:.3g} Hz; sd ln|Y(pivot)| {s/np.sqrt(n):.5f}")
run(0.1,1e4); run(10,1e4); run(100,1e5); run(0.01/2/np.pi,100/2/np.pi)
# Orazem 2006 Table II: is Q drift what a slope change alone gives?
a=np.array([.856,.872,.877]);Q=np.array([22.7,19.1,18.5])
for i in(1,2):
    print("0.5h ->",[3,6][i-1],"h: observed dlnQ",round(np.log(Q[i]/Q[0]),3),{f"{f:g} Hz":round(-(a[i]-a[0])*np.log(2*np.pi*f),3) for f in(1e3,5e3,1e4,15.5e3)})
print("da=0.007 -> dlnQ",{f:round(.007*np.log(2*np.pi*f),3) for f in(1e3,1e4)})
# C_eff formulas with a typical set, modern notation
Q,a,Re,Rf=2e-5,.88,10.,1e4
print("Brug blocking",Q**(1/a)*Re**((1-a)/a),"normal (Rf)",Q**(1/a)*Rf**((1-a)/a))
# Propagation of the (lnQ, alpha) covariance into ln C = (lnQ + (1-a) ln R)/a, R taken as exact
def prop(R,f1=10,f2=1e4,n=50,Q=2e-5,a=.88,s=.01):
    L=np.log(2*np.pi*np.logspace(np.log10(f1),np.log10(f2),n))
    A=np.vstack([np.c_[np.ones(n),L],np.c_[np.zeros(n),np.full(n,np.pi/2)]]); C=np.linalg.inv(A.T@A)*s*s
    J=np.array([1/a,-(np.log(Q)+np.log(R))/a**2])
    full=(J@C@J)**.5; diag=(J**2@np.diag(C))**.5
    print(f"R={R:g} ohm cm2, {f1}-{f2:g} Hz: sd lnC full cov {full:.4f}, covariance ignored {diag:.4f}, ratio {diag/full:.2f}")
prop(10.); prop(1e4)
# Orazem 2006 Table II -> blocking surface formula of Brug (own calculation; R_ct term neglected)
a=np.array([.856,.872,.877]);Q=np.array([22.7,19.1,18.5])*1e-6;Re=np.array([10.65,10.45,11.4])
C=Q**(1/a)*Re**((1-a)/a); print("C uF/cm2",(C*1e6).round(2),"rel",(C/C[0]-1).round(3),"Q rel",(Q/Q[0]-1).round(3),"f=1/(2pi Re C)",(1/(2*np.pi*Re*C)).round(0))
# correlation of ln|Y(f)| with alpha across the 10 Hz-10 kHz window
n=50;L=np.log(2*np.pi*np.logspace(1,4,n));A=np.vstack([np.c_[np.ones(n),L],np.c_[np.zeros(n),np.full(n,np.pi/2)]]);V=np.linalg.inv(A.T@A)
for f in(10,100,316.2,1e3,1e4):
    v=np.array([1,np.log(2*np.pi*f)]);print(f"corr(ln|Y({f:g} Hz)|,alpha) = {(V@v)[1]/np.sqrt((v@V@v)*V[1,1]):.2f}")
