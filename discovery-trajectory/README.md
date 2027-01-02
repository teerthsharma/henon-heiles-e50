# How the reversible chain and the centres at 1/50 were found

**Private review copy for Teerth Sharma • 31 December 2026 discovery work • Physics Commons #18725**

This partial record of the original Codex work on Sharma’s Hénon–Heiles construction contains six user-visible progress messages and excerpts of 28 shell commands. Twenty-four commands have output excerpts. Twenty of those outputs carry an original clock reading. No public release or recheck has been made with this material.

## Where to look

| Entries | Evidence |
|---|---|
| 01–11 | The first pair of saddles at energy 1/25, numerical shooting, the symmetry line, joining a strip to its reflection and the first bridge. |
| 12–18 | The change to 1/50, provisional flight lengths 157 and 150, a failed library load, a failed comparison, the altered comparison and shooting corrections. |
| 19–28 | The two paths during computation. A shared extension of 2,342 links gives 2,499 and 2,492 links. Including the starting point of each gives 2,500 and 2,493 centres. |
| 29–34 | The report of 4,993 centres, interval checks and the first merge. The checked links also include anchor loops. |

In item 16 the solver propagates the perpendicular correction forward. The endpoint lies on the reversing line. The command then solves the remaining component backward. Items 23 and 28 show the last reported corrections. A small computed residual motivated the interval checks. The residual by itself cannot certify a crossing.

## What the time fields mean

The app dates the enclosing turn from 2026-12-31 04:08:16 UTC to 2027-01-01 02:01:48 UTC. Its user-visible items have an order but no individual timestamp field. The printed times come directly from `Get-Date -Format o` in the corresponding command. They retain the original UTC offset and fractional seconds. They date a clock reading within that command. A log read may report an earlier calculation. A long-running command may appear with its final output after earlier progress checks. No message or command start time was estimated. The 20 explicit samples run from 05:22:11 to 07:00:42 UTC on 31 December.

## Selection and gaps

The headings, numbering, labels and this guide were added for review. Each quoted block is a contiguous excerpt of a user-visible message, a shell command or its displayed output. Separate blocks may omit intervening text. Line endings are normalized to LF. Code inside shell commands appears as recorded. Fragments can omit quoting, launch configuration, paths or other commands in the same invocation. The fragments are evidence of the original work and are unsuitable as a replay script.

The selection omits original prompts, unrelated projects, private identifiers, absolute user paths, configuration, benchmark materials and full dumps. It does not cover all attempts, other workers or the later independent replay. Items 14 and 15 retain errors. Item 14 ends immediately before the path in the error. The messages report the conclusions held at the time.

The source is the supported conversation view of this same work. Two further reads of the selected messages, commands and outputs agreed with the first extraction after normalization. The accompanying [JSON](excerpts.json) preserves the blocks individually. The [manifest](SHA256SUMS) identifies these two review files. It cannot attest to the completeness of the original conversation.

For the calculation and its checks, see [the original release at its pinned revision](https://github.com/teerthsharma/henon-heiles-e50/tree/cb4a200735a8fc0c91a7f06aebc2ff0f895e253d).

## 01 · Saddles on the section at 1/25

Clock in this output · `2026-12-31T10:52:11.8117794+05:30`

**Command excerpts**

~~~text
& "$out/hh/probe.exe" 0.04 1 8
~~~

~~~text
Get-Date -Format o
~~~

**Output excerpts**

~~~text
0.104721285736556 -0.219172568693226 tr 2.04876735728489 D 1.24657272540545 0.0114124787297811 -0.000530246983996507 0.802194631879441 T 6.49438527013026 mu 1.24655910723217 dir 0.999999288053613 -0.00119326957013876
0.104721285736557 0.219172568693226 tr 2.04876735728489 D 0.802194631879441 0.0114124787297857 -0.000530246983993975 1.24657272540545 T 6.49438527013026 mu 1.24655910723216 dir 0.0256742322629492 0.999670362568436
2026-12-31T10:52:11.8117794+05:30
~~~

## 02 · Early uncertainty in the separation

No time printed in this excerpt.

**Progress message**

~~~text
At \(1/25\), one candidate connection passes within roughly \(10^{-9}\) of the next saddle. Ordinary double precision and higher precision disagree on the much smaller separation that matters for the proof. I’ll use interval bounds to check whether the crossing survives rounding. The standard covering certificate remains open.
~~~

## 03 · First shooting code at 1/25

No time printed in this excerpt.

**Command excerpts**

~~~text
    def trial(d,n):
        p=mid(add(z,mul(v,d)))
        path=[p]
        for i in range(times):
            p=step(p,E,n)
            path.append(p)
        return path
    d=(A('1e-7')*mu**(A(seed)-times)).mid()
    der=None;before=None;g=None
    for ix,n in enumerate([28,28,30,32,36,44,54,62,70,76,78,78]):
~~~

~~~text
    jobs=[(-1,(1,25),dest,202,'66.5'),(1,(1,25),dest,199,'63.5')]
~~~

~~~text
Set-Content -Encoding utf8 30/shoot.py
~~~

## 04 · Initial shooting residuals

Clock in this output · `2026-12-31T10:57:36.4121702+05:30`

**Command excerpts**

~~~text
Get-Date -Format o
~~~

~~~text
Get-Content private/hh/shoot.log -Tail 5
~~~

**Output excerpts**

~~~text
2026-12-31T10:57:36.4121702+05:30
-1 trial 0 28 1.073755264481812e-20 ['0.314917848246359893', '6.38289606538820060e-5'] error 6.3829e-5 seconds 5.07
1 trial 1 28 1.074829019746294e-20 ['-0.259620486630820999', '-0.00614917257540793143'] error -0.0061492 seconds 5.05
-1 trial 1 28 1.074829019746294e-20 ['0.314917228775149297', '0.000508582543780145125'] error 0.00050858 seconds 5.15
1 trial 2 30 1.069512168380372e-20 ['-0.259678493051398905', '1.34293489029877928e-5'] error 1.3429e-5 seconds 5.53
-1 trial 2 30 1.073601164132476e-20 ['0.314917858159890991', '-3.67110103178597208e-8'] error -3.6711e-8 seconds 5.63
~~~

## 05 · Short paths approach the reversing line

Clock in this output · `2026-12-31T10:58:21.5585982+05:30`

**Command excerpts**

~~~text
Get-Content "$hh/shoot.log" -Tail 3
~~~

~~~text
Get-Date -Format o
~~~

**Output excerpts**

~~~text
-1 trial 5 44 1.073601252705466e-20 ['0.314917858159894270', '-2.06349470095202569e-29'] error -2.0635e-29 seconds 12.08
1 trial 6 54 1.069523724426996e-20 ['-0.259678493328026626', '-2.05530330145662581e-34'] error -2.0553e-34 seconds 16.82
-1 trial 6 54 1.073601252705466e-20 ['0.314917858159894270', '-1.46231709275792985e-44'] error -1.4623e-44 seconds 17.18
2026-12-31T10:58:21.5585982+05:30
~~~

## 06 · Symmetry and the length constraint

No time printed in this excerpt.

**Progress message**

~~~text
I’m testing a proof that uses the symmetry of the return map to connect two saddles. The first numerical paths cross the symmetry line, but the proof needs bounds along the entire paths. This approach may exceed the official checker’s 200-set limit, so I’ll report the mathematical result and the checker verdict separately.
~~~

## 07 · Longer trial and a failed run

Clock in this output · `2026-12-31T10:58:49.2426704+05:30`

**Command excerpts**

~~~text
Get-Content private/hh/long.log -Tail 3
~~~

~~~text
Get-Content private/hh/shoot.log -Tail 3
~~~

~~~text
Get-Date -Format o
~~~

**Output excerpts**

~~~text
1 trial 0 36 1.166261152994106e-32 ['-0.259641551922795624', '-0.00490732736089417939'] error -0.0049073 seconds 13.86
-1 trial 0 36 1.166261152994106e-32 ['0.314917848246359893', '6.38289606538820112e-5'] error 6.3829e-5 seconds 14.03
~~~

~~~text
NameError: name 'mag' is not defined
2026-12-31T10:58:49.2426704+05:30
~~~

## 08 · Reflection and strip matching

No time printed in this excerpt.

**Command excerpts**

~~~text
def reflect(v):return v[0],-v[1]
~~~

~~~text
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
~~~

~~~text
def evaluate_certificate(paths,sums,enclosures,verbose):
    obs=[unpack(row) for row in enclosures];a,c=obs[:2]
    p=getpoint(paths[0]['anchor']);q=reflect(p)
    u=direction(eigen(a[1])[1]);v=direction(eigen(c[1])[1])
    radius=A('2e-32').mid()
    X=Box(p,u,reflect(v),radius,radius);Y=Box(q,v,reflect(u),radius,radius)
    X.valid();Y.valid()
    check(norm(sub(p,q))>X.radius()+Y.radius(),'overlapping anchors')
    result=[];i=2
    for s,obj,b,e in zip((-1,1),paths,(X,Y),(a,c)):
        trajectory=[getpoint(row) for row in obj['path']]
        n=len(trajectory)-1
        result.append(half(s,b,e,trajectory,obs[i:i+n],verbose))
        i+=n
    check(i==len(obs),'wrong number of enclosures')
    length=2*sum(len(o['path']) for o in paths)
    return dict(energy='1/25',sha256=sums,bits=PREC,order=ORDER,length=length,
          block_entropy_bound='log(2)/'+str(length),arcs=result)
~~~

~~~text
Set-Content -Encoding utf8 30/bridge.py
~~~

## 09 · Residuals after extending the paths

Clock in this output · `2026-12-31T11:01:53.2925933+05:30`

**Command excerpts**

~~~text
Get-Date -Format o
~~~

~~~text
Get-Content private/hh/long2.log -Tail 2
~~~

**Output excerpts**

~~~text
2026-12-31T11:01:53.2925933+05:30
1 trial 4 76 1.161665058384360e-32 ['-0.259678493328026626', '-2.67011110533375564e-65'] error -2.6701e-65 seconds 37.02
-1 trial 4 76 1.166093872834652e-32 ['0.314917858159894270', '2.39463307876471553e-66'] error 2.3946e-66 seconds 37.79
~~~

## 10 · Two halves of the 1/25 bridge

Clock in this output · `2026-12-31T11:03:09.0561694+05:30`

**Command excerpts**

~~~text
Get-Content private/hh/bridge.json
~~~

~~~text
Get-Date -Format o
~~~

**Output excerpts**

~~~text
  "energy": "1/25",
~~~

~~~text
  "bits": 400,
  "order": 78,
  "length": 1306,
  "block_entropy_bound": "log(2)/1306",
  "arcs": [
    {
      "half_steps": 328,
      "forward_links_including_loop": 329,
      "minimum_exit_ratio": "1.2223679883506",
      "minimum_entry_ratio": "1.0030000000000",
      "terminal_center": [
        "0.31491785815989427027802502723592",
        "-3.2438572001350928763404457173337e-83"
      ],
~~~

~~~text
      "splice_determinant_bound": "1.6057818310137917e-16",
      "splice_margin_ratio": "4041796.379690",
      "minimum_return_speed": "0.040591819548203",
      "maximum_return_time": "6.4943852701303"
    },
    {
      "half_steps": 325,
      "forward_links_including_loop": 326,
      "minimum_exit_ratio": "1.2465591071643",
      "minimum_entry_ratio": "1.0030000000000",
      "terminal_center": [
        "-0.25967849332802662562466894606167",
        "1.4626960704198539079084796941188e-81"
      ],
~~~

~~~text
2026-12-31T11:03:09.0561694+05:30
~~~

## 11 · Check of the two interval runs

No time printed in this excerpt.

**Progress message**

~~~text
Both interval calculations passed at \(1/25\). They agreed on all 5,224 enclosed quantities across 653 centers. The two calculations share the final geometric check, so I’m testing that step with deliberately broken inputs and writing out the argument that turns the crossings into positive entropy.
~~~

## 12 · Flight search at 1/50

No time printed in this excerpt.

**Command excerpts**

~~~text
g++ -O3 -std=c++20 30/trace.cpp -lquadmath -o "$hh/tiny.exe"
~~~

~~~text
foreach ($k in 1,2){& "$hh/tiny.exe" 0.02 $k 1e-6 265 15
~~~

**Output excerpts**

~~~text
135 0.078025004658802924 -0.16696526258393815 1
150 0.14244477882525747 -0.14217961544693875 1
165 0.12849590794130725 0.15147358019527407 2
180 0.074835297505410667 0.16698595581954614 2
~~~

~~~text
135 0.038391018026629954 0.1863123691444579 2
150 -0.18737263726216391 -0.016811129097660728 0
165 0.039321503216113239 -0.18575100904574457 1
180 0.051602405552950405 -0.17162043978447686 1
~~~

## 13 · Original trial comparison and extension length

No time printed in this excerpt.

**Command excerpts**

~~~text
    cli.add_argument('--tail',type=int,default=2342)
~~~

~~~text
    for k,flight in ((-1,157),(1,150)):
~~~

~~~text
            check(norm(sub(p,first(q,A(1)/50,158,A(1)/8)))<A('1e-164'),'discovery mismatch')
~~~

## 14 · Library load failure

Clock in this output · `2026-12-31T11:34:14.4120003+05:30`

**Command excerpts**

~~~text
Get-Content private/hh/mt.log -Tail 8
~~~

~~~text
Get-Date -Format o
~~~

**Output excerpts**

~~~text
FileNotFoundError: Could not find module 
~~~

~~~text
2026-12-31T11:34:14.4120003+05:30
~~~

## 15 · Static build and failed comparison

No time printed in this excerpt.

**Command excerpts**

~~~text
g++ -O3 -Wall -Wextra -std=c++20 -shared 30/fast_centres.cpp -o "$hh/fast.dll" -static -lgmp
~~~

~~~text
python -B 30/multiple.py "$hh/fast.dll" "$hh/e50" --trial *> "$hh/mt.log"
~~~

~~~text
Get-Content "$hh/mt.log" -Tail 15
~~~

**Output excerpts**

~~~text
anchor -1 ['0.0529054585137214617191289399488', '-0.164022176335936487192883335293'] error 3.6316149e-196 mu 1.0778029234981950844 dir ['0.967781821931276456', '-0.251790280073276674']
~~~

~~~text
ArithmeticError: discovery mismatch
~~~

## 16 · Revised comparison and forward and backward correction code

No time printed in this excerpt.

**Command excerpts**

~~~text
def approx(z,bits,order,den=50):
~~~

~~~text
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
    dest.write_text(json.dumps(d,indent=1)+'\\n')
    dest.replace(path)
~~~

~~~text
    cli.add_argument('--tail',type=int,default=2342)
~~~

~~~text
    for k,flight in ((-1,157),(1,150)):
~~~

~~~text
            check(sum(abs(e)for e in sub(p,first(q,A(1)/50,158,A(1)/8)))<A('1e-164'),'discovery mismatch')
~~~

~~~text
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
~~~

~~~text
repo/research/astra/30/multiple.py
~~~

## 17 · Second trial with both orientations

No time printed in this excerpt.

**Command excerpts**

~~~text
python -B 30/multiple.py "$hh/fast.dll" "$hh/e50" --trial *> "$hh/mt.log"
~~~

~~~text
Get-Content "$hh/mt.log" -Tail 15
~~~

**Output excerpts**

~~~text
initial 2 9.7277877101e-7 6.011449e-6
initial 3 9.7276778794e-7 1.869846e-9
initial 4 9.7276778452e-7 -1.056037e-14
initial 5 9.7276778452e-7 1.854916e-23
anchor 1 ['0.0529054585137214617191289399488', '0.164022176335936487192883335293'] error 1.8444077e-196 mu 1.0778029234981950844 dir ['-0.0171499750713885473', '0.999852928362492096']
~~~

~~~text
timing 656 207 0.13756589999684365 ['0.05285151795943616948052210', '0.1661736753625142107771242']
initial 0 1.0000000000e-6 -0.01681113
initial 1 9.8517063324e-7 0.0002111688
initial 2 9.8535459786e-7 -2.079620e-6
initial 3 9.8535280382e-7 -1.914530e-10
initial 4 9.8535280365e-7 1.743136e-16
~~~

## 18 · Iteration of the second shooting parameter

Clock in this output · `2026-12-31T11:35:15.8123765+05:30`

**Command excerpts**

~~~text
Get-Content private/hh/mt.log -Tail 8
~~~

~~~text
Get-Date -Format o
~~~

**Output excerpts**

~~~text
initial 0 1.0000000000e-6 -0.01681113
initial 1 9.8517063324e-7 0.0002111688
initial 2 9.8535459786e-7 -2.079620e-6
initial 3 9.8535280382e-7 -1.914530e-10
initial 4 9.8535280365e-7 1.743136e-16
initial 5 9.8535280365e-7 -1.461196e-26
~~~

~~~text
2026-12-31T11:35:15.8123765+05:30
~~~

## 19 · Start of the 2,499-link corrections

Clock in this output · `2026-12-31T11:35:32.1487422+05:30`

**Command excerpts**

~~~text
Get-Content private/hh/m50.log -Tail 3
~~~

~~~text
Get-Date -Format o
~~~

**Output excerpts**

~~~text
initial 5 9.7276778452e-7 1.854916e-23
  links 500 of 2499 seconds 0.96
  links 1000 of 2499 seconds 1.91
~~~

~~~text
2026-12-31T11:35:32.1487422+05:30
~~~

## 20 · First correction of the upper path

Clock in this output · `2026-12-31T11:35:41.6643064+05:30`

**Command excerpts**

~~~text
Get-Content private/hh/m50.log -Tail 6
~~~

~~~text
Get-Date -Format o
~~~

**Output excerpts**

~~~text
  links 1500 of 2499 seconds 2.85
  links 2000 of 2499 seconds 3.75
144 48 initial residual 1.007281e-12 update 5.125298e-12 launch 9.725315e-42 arrival ['0.2151159806847409655', '9.598059608932038111e-240'] seconds 4.61
  links 500 of 2499 seconds 2.19
  links 1000 of 2499 seconds 4.38
  links 1500 of 2499 seconds 6.58
~~~

~~~text
2026-12-31T11:35:41.6643064+05:30
~~~

## 21 · Order 125 on the upper path

Clock in this output · `2026-12-31T11:36:57.3900802+05:30`

**Command excerpts**

~~~text
Get-Content "$hh/m50.log" -Tail 5
~~~

~~~text
Get-Date -Format o
~~~

**Output excerpts**

~~~text
  links 500 of 2499 seconds 8.58
  links 1000 of 2499 seconds 17.11
  links 1500 of 2499 seconds 26.48
  links 2000 of 2499 seconds 35.48
375 125 initial residual 3.540405e-43 update 2.815371e-42 launch 6.037172e-83 arrival ['0.2151159806847409655', '2.172923689948438851e-311'] seconds 44.6
~~~

~~~text
2026-12-31T11:36:57.3900802+05:30
~~~

## 22 · Order 201 on the upper path

Clock in this output · `2026-12-31T11:40:10.0391260+05:30`

**Command excerpts**

~~~text
Get-Content private/hh/m50.log -Tail 3
~~~

~~~text
Get-Date -Format o
~~~

**Output excerpts**

~~~text
  links 1500 of 2499 seconds 124.63
  links 2000 of 2499 seconds 168.5
630 201 initial residual 3.079384e-83 update 2.266634e-82 launch 6.037172e-83 arrival ['0.2151159806847409655', '1.189419777273344652e-358'] seconds 211.83
~~~

~~~text
2026-12-31T11:40:10.0391260+05:30
~~~

## 23 · Final reported upper correction

Clock in this output · `2026-12-31T11:44:00.4441187+05:30`

**Command excerpts**

~~~text
Get-Content private/hh/m50.log -Tail 4
~~~

~~~text
Get-Date -Format o
~~~

**Output excerpts**

~~~text
  links 1000 of 2499 seconds 109.31
  links 1500 of 2499 seconds 157.54
  links 2000 of 2499 seconds 198.43
656 207 initial residual 6.324469e-164 update 5.445962e-163 launch 6.037172e-83 arrival ['0.2151159806847409655', '4.012511593474803527e-438'] seconds 237.47
~~~

~~~text
2026-12-31T11:44:00.4441187+05:30
~~~

## 24 · Transition to 2,492 links on the lower path

Clock in this output · `2026-12-31T11:44:34.8404975+05:30`

**Command excerpts**

~~~text
Get-Date -Format o
~~~

~~~text
Get-Content private/hh/m50.log -Tail 4
~~~

**Output excerpts**

~~~text
2026-12-31T11:44:34.8404975+05:30
  links 2000 of 2492 seconds 7.29
218 72 initial residual 3.618662e-22 update 1.911057e-21 launch 1.426577e-64 arrival ['-0.1880082124632229325', '-1.183052186166774711e-271'] seconds 9.16
  links 500 of 2492 seconds 7.68
  links 1000 of 2492 seconds 15.99
~~~

## 25 · Order 201 on the lower path

Clock in this output · `2026-12-31T11:48:18.1364284+05:30`

**Command excerpts**

~~~text
Get-Content private/hh/m50.log -Tail 2
~~~

~~~text
Get-Date -Format o
~~~

**Output excerpts**

~~~text
  links 2000 of 2492 seconds 158.67
630 201 initial residual 1.623628e-80 update 1.220478e-79 launch 6.115279e-83 arrival ['-0.1880082124632229325', '3.044914629819762309e-356'] seconds 198.64
2026-12-31T11:48:18.1364284+05:30
~~~

## 26 · First order 207 report on the lower path

Clock in this output · `2026-12-31T11:52:23.8339600+05:30`

**Command excerpts**

~~~text
Get-Content ../../../private/hh/m50.log -Tail 3
~~~

~~~text
Get-Date -Format o
~~~

**Output excerpts**

~~~text
  links 1500 of 2492 seconds 138.17
  links 2000 of 2492 seconds 187.47
656 207 initial residual 6.201837e-158 update 5.219852e-157 launch 6.115279e-83 arrival ['-0.1880082124632229325', '5.259279195799294478e-433'] seconds 235.81
2026-12-31T11:52:23.8339600+05:30
~~~

## 27 · Six-worker command and its completed lower path

No time printed in this excerpt.

**Command excerpts**

~~~text
python -B 30/multiple.py "$hh/fast.dll" "$hh/e50" --jobs 6 *> "$hh/m50.log"
~~~

~~~text
Get-Content "$hh/m50.log" -Tail 15
~~~

**Output excerpts**

~~~text
  links 500 of 2492 seconds 40.52
  links 1000 of 2492 seconds 78.78
  links 1500 of 2492 seconds 118.64
  links 2000 of 2492 seconds 158.67
630 201 initial residual 1.623628e-80 update 1.220478e-79 launch 6.115279e-83 arrival ['-0.1880082124632229325', '3.044914629819762309e-356'] seconds 198.64
  links 500 of 2492 seconds 45.76
  links 1000 of 2492 seconds 91.02
  links 1500 of 2492 seconds 138.17
  links 2000 of 2492 seconds 187.47
656 207 initial residual 6.201837e-158 update 5.219852e-157 launch 6.115279e-83 arrival ['-0.1880082124632229325', '5.259279195799294478e-433'] seconds 235.81
  links 500 of 2492 seconds 46.66
  links 1000 of 2492 seconds 91.14
  links 1500 of 2492 seconds 138.18
  links 2000 of 2492 seconds 185.35
656 207 initial residual 1.591924e-196 update 1.478915e-196 launch 6.115279e-83 arrival ['-0.1880082124632229325', '-1.582656763919169018e-468'] seconds 237.41
~~~

## 28 · Final correction in the output of a timed read

Clock in this output · `2026-12-31T11:56:16.3281052+05:30`

**Command excerpts**

~~~text
Get-Content private/hh/m50.log -Tail 3
~~~

~~~text
Get-Date -Format o
~~~

**Output excerpts**

~~~text
  links 1500 of 2492 seconds 138.18
  links 2000 of 2492 seconds 185.35
656 207 initial residual 1.591924e-196 update 1.478915e-196 launch 6.115279e-83 arrival ['-0.1880082124632229325', '-1.582656763919169018e-468'] seconds 237.41
~~~

~~~text
2026-12-31T11:56:16.3281052+05:30
~~~

## 29 · Both sets of centres awaiting interval checks

No time printed in this excerpt.

**Progress message**

~~~text
Both candidate paths for \(E=1/50\) are ready. They contain 4,993 centre returns between them. I’m checking each one with interval arithmetic. The small numerical residuals alone don’t establish chaos.
~~~

## 30 · Interval checks on the two files

Clock in this output · `2026-12-31T12:23:08.3268440+05:30`

**Command excerpts**

~~~text
Get-Content private/hh/firstNeg.log -Tail 1
~~~

~~~text
Get-Content private/hh/firstPos.log -Tail 1
~~~

~~~text
Get-Date -Format o
~~~

**Output excerpts**

~~~text
returns 2452 of 2501 elapsed 2311.21
returns 1852 of 2494 elapsed 1576.44
~~~

~~~text
2026-12-31T12:23:08.3268440+05:30
~~~

## 31 · First half passes

No time printed in this excerpt.

**Progress message**

~~~text
The first half of the \(E=1/50\) certificate passed all 2,501 interval checks, including the anchor loop. The crossing determinant is bounded away from zero by about \(1.7\times10^{-53}\). The second half and the separate variational run are still in progress.
~~~

## 32 · Second half approaches completion

Clock in this output · `2026-12-31T12:30:20.9159451+05:30`

**Command excerpts**

~~~text
Get-Content private/hh/firstPos.log -Tail 1
~~~

~~~text
Get-Date -Format o
~~~

**Output excerpts**

~~~text
returns 2452 of 2494 elapsed 2010.58
2026-12-31T12:30:20.9159451+05:30
~~~

## 33 · First geometry merge

Clock in this output · `2026-12-31T12:30:42.2102419+05:30`

**Command excerpts**

~~~text
Get-Content private/hh/merge50.log -Tail 2
~~~

~~~text
Get-Date -Format o
~~~

**Output excerpts**

~~~text
geometry replayed from two caches {'min_gap': 4993, 'base': '1001327/1000000', 'entropy_strict_lower': '2654/2001327'}
~~~

~~~text
2026-12-31T12:30:42.2102419+05:30
~~~

## 34 · Report on the joined halves

No time printed in this excerpt.

**Progress message**

~~~text
Both halves at \(E=1/50\) passed and joined. The first interval method now supports a proposed entropy bound above \(2654/2001327\) per return. Your Monodromy code passed 4,995 box checks, and Separatrix agreed on all 9,994 decisions. I’m repeating the full run and checking it with a different integrator.
~~~
