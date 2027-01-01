"""Taylor enclosure of the actual Hénon–Heiles first-return map at rational centres.
Only Python integers and python-flint Arb balls enter the enclosure. No time
series downloaded or imported. The two-dimensional basis is (y, p_y).
"""
from flint import arb as A,ctx
from functools import lru_cache
from math import factorial
import sys,time

def check(c,msg):
    if not c:raise ArithmeticError(msg)

def mid(z):return tuple(x.mid() for x in z)
def dot(a,b):return a[0]*b[0]+a[1]*b[1]
def add(a,b):return (a[0]+b[0],a[1]+b[1])
def sub(a,b):return (a[0]-b[0],a[1]-b[1])
def mul(a,t):return (a[0]*t,a[1]*t)
def norm(v):return dot(v,v).sqrt()
def unit(v):return mul(v,1/norm(v))
def perp(v):return -v[1],v[0]
def mv(D,v):return dot(D[0],v),dot(D[1],v)
def transpose(D):return (D[0][0],D[1][0]),(D[0][1],D[1][1])
def compose(D,B):return transpose(tuple(mv(D,v)for v in transpose(B)))
def inv(D):
    (a,b),(c,d)=D
    det=a*d-b*c
    return (d/det,-b/det),(-c/det,a/det)
def shift(D,e):return (D[0][0]+e,D[0][1]),(D[1][0],D[1][1]+e)
def identity():return (A(1),A(0)),(A(0),A(1))
def eigen(D):
    b=(D[0][0]+D[1][1])/2
    mu=b+(b*b-1).sqrt()
    v=unit((D[0][1],mu-D[0][0]))
    if v[0]<0:v=mul(v,-1)
    return mu,v
def txt(z,d=92):return z.mid().str(d,radius=False)
def fmt(z,d=8):return [txt(x,d) for x in z]

@lru_cache(None)
def majorants(order,bits):
    # B_n bounds each n-th normalized position derivative for all real times.
    B=[A(1)/3,A(3)/10]
    for k in range(order+1):
        B.append((B[k]+2*sum(B[j]*B[k-j] for j in range(k+1)))/((k+1)*(k+2)))
    return B

def expansion(state,n):
    x=[state[0],state[2]];y=[state[1],state[3]]
    for k in range(n-1):
        xy=x[0]*y[k]; d=A(0)
        for i in range(1,k+1):xy+=x[i]*y[k-i]
        for i in range((k+1)//2):d+=y[i]*y[k-i]-x[i]*x[k-i]
        d=d+d
        if k%2==0:
            u=x[k//2];v=y[k//2]
            d+=(v-u)*(v+u)
        den=(k+1)*(k+2)
        x.append((-x[k]-2*xy)/den);y.append((d-y[k])/den)
    return x,y

def evaljet(f,t):
    w=f[-1];v=A(0)
    for q in reversed(f[:-1]):v=v*t+w;w=w*t+q
    return w,v

def evaluate(polys,t,rx,rv):
    x,p=evaljet(polys[0],t);y,q=evaljet(polys[1],t)
    return x+rx,y+rx,p+rv,q+rv

def speed(E,z):
    y,q=z
    return (2*E-y*y-q*q+2*y*y*y/3).sqrt()

def batch_parameters(n,dt):
    B=majorants(n,ctx.prec)
    # Taylor polynomials for position through n, velocity through n-1.
    radius=B[n+1]*dt**n
    return A(0,(radius*dt).upper()),A(0,(radius*(n+1)).upper())

def first(z,E,n=80,step=None,rigorous=True,info=False):
    y,q=z;p=speed(E,z)
    if step is None:step=A(1)/8
    check(0<step and step<=A(1)/4 and step.is_exact(),'dyadic step required')
    check(0<E and E<A(41)/1000 and y*y<A(1)/9 and p>A(1)/100,'initial domain')
    rx,rv=batch_parameters(n,step) if rigorous else (A(0),A(0))
    state=A(0),y,p,q
    turns=0;t=A(0)
    # x solves x'' + (1 + 2y)x = 0. The global disk bound and
    # Sturm separation give at most one zero per step (length at most 1/4).
    for index in range(512):
        pol=expansion(state,n)
        out=evaluate(pol,step,rx,rv)
        sign=out[0]
        check(sign>0 or sign<0,'step boundary straddles zero')
        if (sign>0)==bool(turns%2):
            turns+=1
            if turns==2:
                # Newton only guesses the root. Certify its two endpoint signs.
                c=step
                for _ in range(12):
                    u,v=evaljet(pol[0],c)
                    new=(c-u.mid()/v.mid()).mid()
                    if new==c:break
                    c=new
                if not rigorous:
                    a,b,r,w=evaluate(pol,c,rx,rv)
                    return mid((b,w))
                a,b,r,w=evaluate(pol,c,rx,rv)
                check(r>A(1)/100,'small return speed')
                err=(4*a.abs_upper()/r.lower()).upper()
                check(err>0,'empty bracket')
                left=(c-err).lower();right=(c+err).upper()
                check(0<left and right<step,'return outside step')
                check(evaljet(pol[0],left)[0]+rx<0 and evaljet(pol[0],right)[0]+rx>0,'no sign bracket')
                h=A(c,err)
                a,b,r,w=evaluate(pol,h,rx,rv)
                check(r>A(1)/100 and t+h<8,'return hypotheses')
                if info:return (b,w),r,t+h
                return b,w
        state=out if rigorous else mid(out)
        t+=step
        check(t<8,'time cap exceeded')
    raise ArithmeticError('no crossing')

if __name__=='__main__':
    ctx.prec=384;E=A(1)/25
    for n in [40,60,72,80]:
        t=time.perf_counter()
        z=(A('.104721285736556'),A('-.219172568693226'))
        out,p,T=first(z,E,n,info=True)
        print(n,time.perf_counter()-t,fmt(out,25),[float(x.rad()) for x in out],float(p),float(T),flush=True)
