# Author audit orchestration only; unmodified pinned numerical/geometry functions.
import bridge as B
from concurrent.futures import ProcessPoolExecutor
from hashlib import sha256
import time,json
from pathlib import Path

def main():
    if not __debug__: raise RuntimeError('Enable assertions')
    B.configure(50)
    docs=[Path('centres50',name).read_bytes() for name in ('neg.json','pos.json')]
    sums=[sha256(x).hexdigest() for x in docs]
    assert sums==['2f29348a15a6ab4ce41562bd063682345fcbcea5f71f0df5d743172e63c742ad','f5adb51a3d265f35c46e74fb9edc847893c537451f156ba075f0aa158f3b15a8']
    paths=list(map(json.loads,docs))
    base=paths[0]['anchor']
    points=[base,[base[0],base[1].lstrip('-')]]+paths[0]['path'][:-1]+paths[1]['path'][:-1]
    assert len(points)==4993
    t=time.monotonic(); result=[]
    assert all(len(row)==8 for row in result)
    with ProcessPoolExecutor(max_workers=6,initializer=B.configure,initargs=(50,)) as pool:
        for start in range(0,len(points),100):
            name=Path(f'chunk-{start:04d}.json')
            if name.exists():
                obj=json.loads(name.read_text())
                assert obj['sums']==sums and obj['start']==start and obj['method']=='bridge.py 704-bit order 151'
                a=obj['rows']; assert len(a)==min(100,len(points)-start)
            else:
                a=list(pool.map(B.pack,points[start:start+100],chunksize=2))
                tmp=name.with_suffix('.tmp')
                tmp.write_text(json.dumps(dict(sums=sums,start=start,method='bridge.py 704-bit order 151',rows=a)))
                tmp.replace(name)
            assert all(isinstance(row,list) and len(row)==8 for row in a)
            result.extend(a)
            print('completed',len(result),'elapsed',round(time.monotonic()-t,1),flush=True)
    assert len(result)==4993
    Path('full-cache.json').write_text(json.dumps(dict(sha256=sums,enclosures=result)))
    report=B.evaluate_certificate(paths,sums,result,False)
    Path('full-report.json').write_text(json.dumps(report,indent=2)+'\n')
    print('PASS',report['markers'],flush=True)

if __name__=='__main__':
    main()
