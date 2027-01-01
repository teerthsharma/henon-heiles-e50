"""Interval proof checker for a symmetric cycle of crossing strips.

The input contains centres only. Floating-point guesses, numerical tangents,
and presumed invariant manifolds are not trusted. All inequalities below are
strict Arb ball comparisons. See the proof for the common second-derivative
bound and the topological gluing argument. This is independent of any score.
"""
from validated import *
from markers import marker,rate
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from dataclasses import dataclass
import argparse,json,hashlib,os

def configure(denominator=25):
    global DEN,PREC,ORDER,E,H,RADIUS,EPS,PRINT,HALF_SIZE,LOW,W0,H0,DECAY,INFLATE
    check(denominator in (25,50),'energy')
    DEN=denominator
    PREC,ORDER,PRINT,delta=(400,78,105,154) if DEN==25 else (704,151,201,316)
    ctx.prec=PREC
    E=A(1)/DEN
    H=A(10)**14
    RADIUS=A(1)/(10**13)
    EPS=A(2)**(-delta)
    profile=(('2e-32','1e-37','3e-33','1.8e-32','.93','1.003') if DEN==25
             else ('2e-82','1e-86','9e-83','1.9e-82','.98','1.0005'))
    HALF_SIZE,LOW,W0,H0,DECAY,INFLATE=profile
configure()
def reflect(v):return v[0],-v[1]
def direction(v):return mid(unit(v))
def matrix(a,b):return transpose((a,b))
def mags(v):return tuple(abs(x).upper() for x in v)
def getpoint(v):
    check(type(v)==list and len(v)==2 and all(type(s)==str and len(s)<260 for s in v),'point shape')
    out=tuple(A(s).mid() for s in v)
    check(all(x.is_finite() and x.is_exact() for x in out),'nonfinite or inexact input')
    return out

def enclosure(z):
    # A central orbit and two coordinate perturbations. The latter use
    # exact dyadic lengths. The Taylor inequality with the global C²
    # bound converts the difference quotients into derivative enclosures.
    P,px,t=first(z,E,ORDER,info=True)
    check(1<t and t<A('7.99'),'time buffer')
    check(norm(z)<A('0.332') and speed(E,z)>A('0.0101') and px>A('0.0101'),'speed buffer')
    columns=[]
    for e in identity():
        z1=add(z,mul(e,EPS))
        Q=first(z1,E,ORDER)
        col=tuple((q-p)/EPS+A(0,(H*EPS/2).upper()) for q,p in zip(Q,P))
        columns.append(col)
    D=transpose(columns)
    det=D[0][0]*D[1][1]-D[0][1]*D[1][0]
    check(det.contains(1),'area preservation checksum')
    return P,D,px,t

def pack(z):
    ctx.prec=PREC
    P,D,px,t=enclosure(getpoint(z))
    # Arb objects are not pickleable. Enclose every computed interval in
    # a decimal interval, then check containment before transferring it.
    values=(*P,*D[0],*D[1],px,t)
    out=[]
    for x in values:
        s=x.str(PRINT)
        if not A(s).contains(x):
            s=(x+A(0,A(10)**(6-PRINT))).str(PRINT-3)
        check(A(s).contains(x),'interval serialization narrowed a bound')
        out.append(s)
    return out
def unpack(row):
    a,b,c,d,e,f,g,h=map(A,row)
    return (a,b),((c,d),(e,f)),g,h

@dataclass
class Box:
    z:tuple
    u:tuple
    v:tuple
    w:A
    h:A
    def axes(self):return matrix(self.u,self.v)
    def radius(self):return norm(self.u)*self.w+norm(self.v)*self.h
    def valid(self):
        check(self.w>0 and self.h>0 and self.radius()<RADIUS,'outside chart radius')
        check(abs(dot(perp(self.u),self.v))>A('0.9'),'singular frame')
        check(norm(self.u)<A('1.1') and norm(self.v)<A('1.1'),'axis length')
        check(norm(self.z)+self.radius()<A('0.332'),'disk check')
        check(speed(E,self.z)>A('0.0101'),'launch speed')
        check(all(a.is_exact() for a in self.z+self.u+self.v+(self.w,self.h)),'chart data must be exact')

def bounds(src,Z,U,V,ev):
    # The output coordinates are centred at Z in the target basis U,V.
    # pos is an enclosure of alpha-independent contributions, including
    # all beta and all second-order errors on the source parallelogram.
    src.valid()
    B=inv(matrix(U,V))
    P,D,px,t=ev
    F=mv(B,sub(P,Z));L=compose(B,compose(D,src.axes()))
    rho=src.radius()
    r=H*rho*rho/2
    across=abs(L[0][0])*src.w
    err=abs(F[0])+abs(L[0][1])*src.h+r*norm(B[0])
    need=abs(F[1])+abs(L[1][0])*src.w+abs(L[1][1])*src.h+r*norm(B[1])
    return (across-err).lower(),need.upper()

def link(src,tgt,ev,slack=None):
    tgt.valid()
    margin,need=bounds(src,tgt.z,tgt.u,tgt.v,ev)
    check(margin>tgt.w and need<tgt.h,
        'edge loses exit or entry '+str((fmt(src.z,10),fmt(tgt.z,10),fmt((margin,tgt.w,need,tgt.h),9))))
    if slack is not None:
        slack.append(min((margin-tgt.w).lower(),(tgt.h-need).lower()))
    return (margin/tgt.w).lower(),(tgt.h/need).lower()

def splice(box):
    # An identity edge into the axis-swapped reflection. Solve for
    # source exit alpha and target entry beta' at given beta and alpha'.
    box.valid()
    z,u,v,w,h=box.z,box.u,box.v,box.w,box.h
    ru=reflect(u);rv=reflect(v)
    angle=abs(dot(perp(u),ru))
    check(angle>0,'zero crossing angle')
    J=inv(matrix(u,mul(ru,-1)))
    delta=sub(reflect(z),z)
    need=[abs(dot(b,delta))+h*(abs(dot(b,v))+abs(dot(b,rv))) for b in J]
    check(all(x<w for x in need),'symmetric strips miss '+str((fmt((angle,w,h),9),fmt(need))))
    return angle.lower(),(w/max(x.upper() for x in need)).lower()

def half(sign,anchor,ev,path,rows,verbose=False,audit=None):
    slack=[]
    def checked(src,tgt,data):
        result=link(src,tgt,data,slack)
        if audit is not None:audit.edge(src,tgt,data)
        return result
    marker(anchor.z,False)
    for j,centre in enumerate(path):marker(centre,j==len(path)-1)
    margin=[];W=A(LOW).mid()
    margin.append(checked(anchor,anchor,ev))
    b=Box(path[0],anchor.u,perp(anchor.u),A(W0).mid(),A(H0).mid())
    margin.append(checked(anchor,b,ev))
    for i,z in enumerate(path[1:]):
        p,D,px,t=rows[i]
        u=direction(mv(D,b.u));v=perp(u)
        avail,need=bounds(b,z,u,v,rows[i])
        # A width proposal does not enter the proof until link checks it.
        width=max(W,(b.w*A(DECAY)).mid())
        if not width<avail:width=(avail*A('.98')).mid()
        height=(need*A(INFLATE)).mid()
        c=Box(z,u,v,width,height)
        margin.append(checked(b,c,rows[i]))
        b=c
        if verbose and (i%30==0 or i+5>=len(rows)):print(sign,i+1,fmt((width,height,*margin[-1])),flush=True)
    angle,ratio=splice(b)
    if audit is not None:audit.identity(b,ratio)
    check(min(slack)>A(10)**6*energy_radius(),'energy tolerance')
    stats=dict(minimum_absolute_slack=txt(min(slack),10),half_steps=len(path),forward_links_including_loop=len(margin),
            minimum_exit_ratio=txt(min(m[0] for m in margin),14),
            minimum_entry_ratio=txt(min(m[1] for m in margin),14),
            terminal_center=fmt(b.z,32),terminal_exit=fmt(b.u,25),
            terminal_sizes=fmt((b.w,b.h),12),splice_determinant_bound=txt(angle,17),
            splice_margin_ratio=txt(ratio,13),
            minimum_return_speed=txt(min(a[2].lower() for a in rows+[ev]),14),
            maximum_return_time=txt(max(a[3].upper() for a in rows+[ev]),14))
    print(json.dumps(stats),flush=True)
    return stats

def energy_radius():return A('1e-76') if DEN==25 else A('1e-180')

def run(dest,jobs,verbose,save=None):
    paths=[];sums=[]
    for (sign,file) in ((-1,'neg.json'),(1,'pos.json')):
        raw=(dest/file).read_bytes()
        sums.append(hashlib.sha256(raw).hexdigest())
        o=json.loads(raw)
        check(o['direction']==sign and o['energy']==1 and o['denominator']==DEN,'wrong parameters')
        check(2<=len(o['path'])<=3000 and o['flight']+1==len(o['path']),'bad length')
        paths.append(o)
    p=getpoint(paths[0]['anchor'])
    q=reflect(p)
    check(p[1]<A('-.15') and q[1]>A('.15'),'anchor separation')
    refs=[paths[0]['anchor'],[paths[0]['anchor'][0],paths[0]['anchor'][1].lstrip('-')]]
    check(getpoint(refs[1])==q,'mirror')
    samples=refs+paths[0]['path'][:-1]+paths[1]['path'][:-1]
    print('verified input shape',len(samples),'Taylor evaluations',len(samples)*3,'workers',jobs,flush=True)
    start=time.perf_counter()
    enclosures=[]
    with ProcessPoolExecutor(max_workers=jobs,initializer=configure,initargs=(DEN,)) as pool:
        for i,row in enumerate(pool.map(pack,samples,chunksize=3)):
            enclosures.append(row)
            if i%40==1:print('enclosures',i+1,'elapsed',round(time.perf_counter()-start,2),flush=True)
    if save:save.write_text(json.dumps(dict(sha256=sums,enclosures=enclosures)))
    return evaluate_certificate(paths,sums,enclosures,verbose)
def evaluate_certificate(paths,sums,enclosures,verbose,audit=None):
    obs=[unpack(row) for row in enclosures];a,c=obs[:2]
    p=getpoint(paths[0]['anchor']);q=reflect(p)
    u=direction(eigen(a[1])[1]);v=direction(eigen(c[1])[1])
    radius=A(HALF_SIZE).mid()
    X=Box(p,u,reflect(v),radius,radius);Y=Box(q,v,reflect(u),radius,radius)
    X.valid();Y.valid()
    check(norm(sub(p,q))>X.radius()+Y.radius(),'overlapping anchors')
    result=[];i=2
    for s,obj,b,e in zip((-1,1),paths,(X,Y),(a,c)):
        trajectory=[getpoint(row) for row in obj['path']]
        n=len(trajectory)-1
        result.append(half(s,b,e,trajectory,obs[i:i+n],verbose,audit))
        i+=n
    check(i==len(obs),'wrong number of enclosures')
    length=2*sum(len(o['path']) for o in paths)
    return dict(energy='1/'+str(DEN),sha256=sums,bits=PREC,order=ORDER,length=length,
          block_entropy_bound='log(2)/'+str(length),markers=rate(length//2),
          energy_radius='1e-76' if DEN==25 else '1e-180',arcs=result)

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('input',type=Path);ap.add_argument('--jobs',type=int,default=2)
    ap.add_argument('--verbose',action='store_true');ap.add_argument('--save-enclosures',type=Path)
    ap.add_argument('--report',type=Path)
    ap.add_argument('--denominator',type=int,choices=[25,50],default=25)
    args=ap.parse_args()
    configure(args.denominator)
    report=run(args.input,args.jobs,args.verbose,args.save_enclosures)
    if args.report:args.report.write_text(json.dumps(report,indent=2)+'\n')
    print('PASS',report['block_entropy_bound'],flush=True)
