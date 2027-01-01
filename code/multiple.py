"""Prepare untrusted centre guesses by a multiple shooting correction.

This file is for numerical discovery only. The interval verifier imports
neither the fixed-point solver nor its approximate derivative estimates.
"""
from validated import *
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import ctypes as ct
import argparse,json,os

def openlib(path):
    global advance
    advance=ct.CDLL(str(path.resolve())).advance
    advance.argtypes=[ct.c_char_p,ct.c_char_p,ct.c_int,ct.c_int,ct.c_int]
    advance.restype=ct.c_int

def approx(z,bits,order,den=50):
    def export(x):
        m,e=x.mid().man_exp()
        e=int(e)+bits
        a=int(m)<<e if e>=0 else int(m)>>(-e)
        return ct.create_string_buffer(format(a,'x').encode(),bits//4+32)
    y,q=map(export,z)
    err=advance(y,q,bits,order,den)
    if err:raise ArithmeticError(('predictor',err,fmt(z,22)))
    return tuple(A((int(p.value,16),-bits)) for p in (y,q))

def diff(z,bits,n):
    p=approx(z,bits,n)
    eps=A(2)**(-bits//2)
    cols=[mul(sub(approx(add(z,mul(e,eps)),bits,n),p),1/eps) for e in identity()]
    return p,transpose(cols)

def saddle(orientation):
    z=A('.0529054585137221'),A('.164022176335937')*orientation
    for bits,n in [(160,53),(240,80),(400,137),(656,207),(656,207),(656,207)]:
        p,D=diff(z,bits,n)
        z=mid(sub(z,mv(inv(shift(D,-1)),sub(p,z))))
    mu,u=eigen(D)
    if orientation*u[1]<0:u=mul(u,-1)
    print('anchor',orientation,fmt(z,30),'error',txt(norm(sub(p,z)),8),'mu',txt(mu,20),'dir',fmt(u,18),flush=True)
    return z,mu.mid(),mid(u)

def initialize(z,mu,u,flight,tail):
    d=A('1e-6').mid()
    def path(d):
        pts=[mid(add(z,mul(u,d)))]
        for i in range(flight):pts.append(approx(pts[-1],124,39))
        return pts
    x=d*1.0001;g=path(x)[-1][1]
    for j in range(12):
        pts=path(d);f=pts[-1][1]
        print('initial',j,txt(d,11),txt(f,7),flush=True)
        if abs(f)<A('1e-22'):break
        x,g,d=d,f,(d-f*(d-x)/(f-g)).mid()
        if not (A('8e-7')<d<A('1.25e-6')):raise ValueError('lost crossing')
    check(abs(f)<A('1e-18'),'no point shot')
    return [mid(add(z,mul(u,d*mu**(-k))))for k in range(tail,0,-1)]+pts

def correct(pool,pts,z,u,bits,n):
    # Each correction is alpha_i*u_i + beta_i*perp(u_i).
    # Propagate the tangent, and solve the perpendicular equation forward.
    t0=time.perf_counter()
    beta=dot(perp(u),sub(z,pts[0])).mid()
    back=[];err=A(0)
    for i,(p,D) in enumerate(pool.map(lambda x:diff(x,bits,n),pts[:-1])):
        T=mv(D,u);V=mv(D,perp(u))
        w=mid(unit(T))
        g=sub(p,pts[i+1])
        err=max(err,norm(g).upper())
        h=add(g,mul(V,beta))
        back.append((u,beta,dot(w,T).mid(),dot(w,h).mid()))
        beta=dot(perp(w),h).mid()
        u=w
        if (i+1)%500==0:print('  links',i+1,'of',len(pts)-1,'seconds',round(time.perf_counter()-t0,2),flush=True)
    # The last point lies on the fixed line of the reversing involution.
    alpha=(-(pts[-1][1]+beta*u[0])/u[1]).mid()
    def update(a,u,beta,alpha):
        return mid(add(a,add(mul(u,alpha),mul(perp(u),beta))))
    new=pts[:]
    new[-1]=update(pts[-1],u,beta,alpha)
    for i in range(len(back)-1,-1,-1):
        u,beta,rate,offset=back[i]
        alpha=((alpha-offset)/rate).mid()
        new[i]=update(pts[i],u,beta,alpha)
    change=max(norm(sub(a,b)).upper() for a,b in zip(pts,new))
    print(bits,n,'initial residual',txt(err,7),'update',txt(change,7),'launch',txt(norm(sub(new[0],z)),7),'arrival',fmt(new[-1],19),'seconds',round(time.perf_counter()-t0,2),flush=True)
    return new,change

def save(path,points,z,k,tail):
    d=dict(energy=1,denominator=50,direction=k,flight=len(points)-1,extension=tail,
           anchor=fmt(z,186),path=[fmt(p,186) for p in points])
    dest=path.with_suffix('.tmp')
    dest.write_bytes((json.dumps(d,indent=1)+'\n').encode('utf8'))
    dest.replace(path)

def main():
    cli=argparse.ArgumentParser()
    cli.add_argument('library',type=Path)
    cli.add_argument('dest',type=Path)
    cli.add_argument('--jobs',type=int,default=3)
    cli.add_argument('--tail',type=int,default=2342)
    cli.add_argument('--sign',type=int,choices=[-1,1])
    cli.add_argument('--resume',type=int,default=0)
    cli.add_argument('--trial',action='store_true')
    args=cli.parse_args()
    ctx.prec=720
    openlib(args.library)
    dest=args.dest;dest.mkdir(exist_ok=True,parents=True)
    for k,flight in ((-1,157),(1,150)):
        if args.sign and k!=args.sign:continue
        z,mu,u=saddle(k)
        if args.trial:
            q=add(z,mul(u,A('0.002')))
            for b,n in [(124,39),(224,70),(400,130),(656,207)]:
                t=time.perf_counter();p=approx(q,b,n)
                print('timing',b,n,time.perf_counter()-t,fmt(p,25),flush=True)
            check(sum(abs(e)for e in sub(p,first(q,A(1)/50,158,A(1)/8)))<A('1e-164'),'discovery mismatch')
        out=dest/('neg.json' if k<0 else 'pos.json')
        if args.resume:
            pts=[tuple(A(v).mid()for v in pair)for pair in json.loads(out.read_text())['path']]
        else:pts=initialize(z,mu,u,flight,args.tail)
        if args.trial:continue
        with ThreadPoolExecutor(args.jobs)as pool:
            for b,n in [(144,48),(218,72),(375,125),(630,201),(656,207),(656,207)][args.resume:]:
                pts,delta=correct(pool,pts,z,u,b,n)
                save(out,pts,z,k,args.tail)
                if delta<A('1e-162'):break
            else:raise ArithmeticError('correction check')
if __name__=='__main__':main()
