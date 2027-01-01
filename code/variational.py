"""Second enclosure route. Different time grid, direct Taylor variational
equations, interval Newton with a global speed bracket and a determinant
checksum. The strip geometry checker is shared with bridge.py."""
import json,sys,time,argparse
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import bridge as B
from validated import A,ctx,check,transpose,identity,mid,norm,txt
from functools import lru_cache
from hashlib import sha256

def configure(denominator=25):
    global N,PRINT,h,E
    B.configure(denominator)
    ctx.prec,N,PRINT=(448,70,114) if denominator==25 else (736,133,207)
    h=A(3)/32
    E=A(1)/denominator
configure()

@lru_cache(None)
def major(N,bits):
    # Uniform bounds B for a position and C for either sensitivity column.
    # We majorize both position and speed at order zero by their global
    # bounds. The variational growth estimate gives 2000 for either part.
    b=[A(1)/3,A(3)/10]
    c=[A(2000),A(2000)]
    for n in range(N):
        p=(n+1)*(n+2)
        b.append((b[n]+2*sum(a*d for a,d in zip(b,b[::-1][1:])))/p)
        c.append((c[n]+4*sum(a*d for a,d in zip(c,b[n::-1])))/p)
    return [(A(0,(v*h**(N+1)).upper()),A(0,((N+1)*v*h**N).upper())) for v in [b[-1],c[-1]]]

def polynomials(state):
    # (x,y, x_y,y_y, x_p,y_p), each stored in ascending powers.
    v=[[a,b] for a,b in state]
    x,y,u,vv,g,w=v
    for n in range(N-1):
        X=-x[n];Y=-y[n];U=-u[n];V=-vv[n];G=-g[n];W=-w[n]
        for i in range(n+1):
            j=n-i
            xi=x[i];yi=y[i];xj=x[j];yj=y[j]
            X-=2*xi*yj
            Y+=yi*yj-xi*xj
            U-=2*(xi*vv[j]+yi*u[j])
            V+=2*(yi*vv[j]-xi*u[j])
            G-=2*(xi*w[j]+yi*g[j])
            W+=2*(yi*w[j]-xi*g[j])
        den=(n+1)*(n+2)
        for a,c in zip(v,(X,Y,U,V,G,W)):a.append(c/den)
    return v

def sample(pol,t,sensitive=False):
    x=pol[-1];p=A(0)
    for i in range(N-1,-1,-1):
        p=p*t+(i+1)*pol[i+1];x=x*t+pol[i]
    ex,ep=major(N,ctx.prec)[int(sensitive)]
    return x+ex,p+ep
def evaluate(z):
    y,q=z
    p=(2*E-q*q-y*y*(1-2*y/3)).sqrt()
    check(p>A('.0101') and norm(z)<A('.332'),'section domain')
    state=[(A(0),p),(y,q),(A(0),(y*y-y)/p),(A(1),A(0)),(A(0),-q/p),(A(0),A(1))]
    zeros=0
    for k in range(84):
        poly=polynomials(state)
        values=[sample(a,h,j>1) for j,a in enumerate(poly)]
        x=values[0][0]
        check(x>0 or x<0,'ambiguous zero')
        if x<0:zeros=1
        if x>0 and zeros:
            # Bracket from endpoint signs. Use the uniform bound |x''|<1/2.
            # Every refinement interval contains the unique root by the
            # mean-value theorem. If the speed bound is initially too
            # coarse, isolate the relevant substep by ordinary bisection.
            lo=A(0);hi=h
            for _ in range(7):
                m=(lo+hi)/2
                xm,_=sample(poly[0],m)
                if xm<0:lo=m
                elif xm>0:hi=m
                else:break
            midpt=(lo+hi)/2;rad=(hi-lo)/2
            window=A(midpt,rad)
            for _ in range(12):
                t=window.mid();x,p=sample(poly[0],t)
                p=p+A(0,window.rad()/2)
                check(p>0,'interval Newton requires positive speed')
                window=t-x/p
                check(window>0 and window<h,'root out of bracket')
            state=[sample(a,window,j>1) for j,a in enumerate(poly)]
            (x,p),(y,q),(u,up),(v,vp),(g,gp),(w,wp)=state
            acc=y*y-y-x*x
            D=((v-q*u/p,w-q*g/p),(vp-acc*u/p,wp-acc*g/p))
            check(x.contains(0) and p>A('.0101') and 1<k*h+window<A('7.99'),'event bound')
            check((D[0][0]*D[1][1]-D[0][1]*D[1][0]).contains(1),'symplectic check')
            return (y,q),D,p,k*h+window
        state=values
    raise ArithmeticError('no return before time cap')

def pack(z):
    P,D,px,t=evaluate(B.getpoint(z))
    v=(*P,*D[0],*D[1],px,t)
    result=[]
    for x in v:
        s=x.str(PRINT)
        check(A(s).contains(x),'serialized interval insufficient')
        result.append(s)
    return result
def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('source',type=Path)
    ap.add_argument('--jobs',type=int,default=2)
    ap.add_argument('--save',type=Path)
    ap.add_argument('--report',type=Path)
    ap.add_argument('--denominator',type=int,choices=[25,50],default=25)
    args=ap.parse_args()
    configure(args.denominator)
    docs=[(args.source/name).read_bytes() for name in ('neg.json','pos.json')]
    paths=list(map(json.loads,docs))
    check([a['direction'] for a in paths]==[-1,1] and all(a['energy']==1 and a['denominator']==args.denominator for a in paths),'parameters')
    sums=[sha256(b).hexdigest() for b in docs]
    base=paths[0]['anchor']
    points=[base,[base[0],base[1].lstrip('-')]]+paths[0]['path'][:-1]+paths[1]['path'][:-1]
    results=[];start=time.perf_counter()
    with ProcessPoolExecutor(max_workers=args.jobs,initializer=configure,initargs=(args.denominator,)) as pool:
        for i,row in enumerate(pool.map(pack,points,chunksize=2)):
            results.append(row)
            if i%25==1:print(i+1,'of',len(points),'elapsed',round(time.perf_counter()-start,1),flush=True)
    if args.save:args.save.write_text(json.dumps(dict(sha256=sums,enclosures=results)))
    report=B.evaluate_certificate(paths,sums,results,False)
    report.update(bits=ctx.prec,order=N,time_step='3/32',method='direct variational equation')
    if args.report:args.report.write_text(json.dumps(report,indent=2)+'\n')
    print('PASS',report['block_entropy_bound'])
if __name__=='__main__':main()
