"""Validate one arc at a time, then join them using the same reflected anchors.

Either half can be checked from its centre file and the negative anchor.
This supports long replays without trusting a saved numerical derivative.
"""
import json, time, argparse
from pathlib import Path
from hashlib import sha256
from concurrent.futures import ProcessPoolExecutor
import bridge as B
from validated import check,A,dot,perp,sub,norm,eigen,ctx

def inputs(directory,sign,den):
    neg=(directory/'neg.json').read_bytes()
    raw=(directory/('neg.json' if sign<0 else 'pos.json')).read_bytes()
    base=json.loads(neg)
    arc=json.loads(raw)
    for s,o in [(-1,base),(sign,arc)]:
        check(o['direction']==s and o['energy']==1 and o['denominator']==den and
              2<=len(o['path'])<=3000 and len(o['path'])==1+o['flight'],'header')
    a=base['anchor']
    check(B.getpoint(a)[1]<A('-.15'),'anchor sign')
    return a,arc,[sha256(b).hexdigest() for b in (neg,raw)]

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('directory',type=Path)
    parser.add_argument('sign',type=int,choices=[-1,1])
    parser.add_argument('output',type=Path)
    parser.add_argument('--jobs',type=int,default=4)
    parser.add_argument('--denominator',type=int,default=50,choices=[25,50])
    parser.add_argument('--variation',action='store_true')
    parser.add_argument('--verbose',action='store_true')
    args=parser.parse_args()
    if args.variation:import variational as method
    else:method=B
    method.configure(args.denominator)
    anchor,arc,sums=inputs(args.directory,args.sign,args.denominator)
    pts=[anchor,[anchor[0],anchor[1].lstrip('-')]]+arc['path'][:-1]
    check(B.getpoint(pts[1])==B.reflect(B.getpoint(pts[0])),'reflection')
    start=time.perf_counter()
    enc=[]
    with ProcessPoolExecutor(max_workers=args.jobs,initializer=method.configure,initargs=(args.denominator,)) as pool:
        for i,row in enumerate(pool.map(method.pack,pts,chunksize=3)):
            enc.append(row)
            if i%50==1:print('returns',i+1,'of',len(pts),'elapsed',round(time.perf_counter()-start,2),flush=True)
    record=dict(sha256=sums,sign=args.sign,variation=args.variation,bits=ctx.prec,enclosures=enc)
    args.output.write_text(json.dumps(record)+'\n')
    obs=[B.unpack(r) for r in enc]
    a,c=obs[:2]
    p=B.getpoint(anchor);q=B.reflect(p)
    u=B.direction(eigen(a[1])[1]);v=B.direction(eigen(c[1])[1])
    r=A(B.HALF_SIZE).mid()
    X=B.Box(p,u,B.reflect(v),r,r);Y=B.Box(q,v,B.reflect(u),r,r)
    X.valid();Y.valid()
    check(norm(sub(p,q))>X.radius()+Y.radius(),'overlapping anchors')
    initial,first=(X,a) if args.sign<0 else (Y,c)
    B.half(args.sign,initial,first,[B.getpoint(z)for z in arc['path']],obs[2:],args.verbose)
    print('PASS on this half only',args.sign)
if __name__=='__main__':main()
