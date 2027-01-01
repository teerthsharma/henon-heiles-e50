import json, time, hashlib
from pathlib import Path
from decimal import Decimal
from concurrent.futures import ProcessPoolExecutor
import bridge as B, variational as V
from validated import A,ctx

def evaluate(job):
    i,point=job
    return i,V.pack(point)

def main():
    if not __debug__: raise RuntimeError('Enable assertions')
    B.configure(50)
    raw=[Path('centres50',f).read_bytes() for f in ('neg.json','pos.json')]
    paths=list(map(json.loads,raw)); sums=[hashlib.sha256(x).hexdigest() for x in raw]
    cache=json.loads(Path('full-cache.json').read_text()); assert cache['sha256']==sums
    base=paths[0]['anchor']; points=[base,[base[0],base[1].lstrip('-')]]+paths[0]['path'][:-1]+paths[1]['path'][:-1]
    assert len(points)==len(cache['enclosures'])==4993
    class Audit:
        def __init__(self):self.rows=[]
        def edge(self,src,tgt,data):
            margin,need=B.bounds(src,tgt.z,tgt.u,tgt.v,data)
            self.rows.append(str(min((margin-tgt.w).lower(),(tgt.h-need).lower()).mid()))
        def identity(self,b,ratio):pass
    # Record exact ordinary-edge slack ranking from original verifier's boxes.
    audit=Audit();report=B.evaluate_certificate(paths,sums,cache['enclosures'],False,audit)
    assert len(audit.rows)==4995
    # source index mapping: first arc anchor twice, then 2499 row sources;
    # second arc anchor twice then 2492 row sources.
    source_indices=[0,0]+list(range(2,2501))+[1,1]+list(range(2501,4993))
    assert len(source_indices)==len(audit.rows)
    worst=sorted(range(len(audit.rows)),key=lambda j:A(audit.rows[j]).mid())[:30]
    ids=sorted(set([0,1,2499,2500,2501,4991,4992]+list(range(0,4993,100))+[source_indices[i] for i in worst]))
    start=time.monotonic()
    ctx.prec=800
    with ProcessPoolExecutor(max_workers=6,initializer=V.configure,initargs=(50,)) as pool:
        result=[]
        for i,row in pool.map(evaluate,((i,points[i]) for i in ids),chunksize=1):
            old=cache['enclosures'][i]
            assert len(old)==len(row)==8
            assert all(A(a).overlaps(A(b)) for a,b in zip(old,row,strict=True)),(i,'disjoint')
            result.append([i,row])
            if len(result)%10==0:print('completed',len(result),'of',len(ids),flush=True)
    Path('targeted-variation.json').write_text(json.dumps(dict(indices=ids,rows=result,compared=8*len(ids),sha256=sums),indent=1)+'\n')
    print('PASS',len(ids),8*len(ids),'elapsed',time.monotonic()-start,flush=True)

if __name__=='__main__':
    main()
