# A reversible strip certificate for the Hénon–Heiles map at energy 1/25

The [hyperbolicity and observation proof](Conjugacy.md) strengthens both calculations. It gives an exact graph model on each constructed set and a sharp observation window.

The [physical clock calculation](Flow.md) encloses the entropy of the corresponding invariant flow sets per unit Hamiltonian time. At energy 1/50 this rate is about 0.00020772586049.

The [Hopf observation](Hopf.md) puts both graphs in one coordinate system using Sharma’s Legion module. The [optimized instrument](Tilt.md) changes the switching vertices. A comparison of two single flights gives noise bounds within \(3\cdot10^{-11}\) of one another and a sharp sampling requirement at the lower energy.

For the lower-energy calculation see [the separate 1/50 proof and replay](E50.md). It uses the same general argument with longer paths and smaller boxes.

Two small rectangles have the same central position and opposite momenta. Suppose an orbit can either stay in the first rectangle or go to the second and return, in the same number of iterates. If every finite sequence of these choices occurs, one momentum sign per block separates exponentially many orbits. The issue is how to prove that the choices can be joined.

Teerth Sharma's [essays](https://teerth.blog/) and [Topological ML Toolkit](https://github.com/teerthsharma/topological-ml-toolkit) ask what can be recovered from a restricted observation. In this example the symmetry that hides a distinction from a position sensor also supplies the second half of an orbit segment. The calculations below use the full state.

**Computer-assisted claim for review.** For every energy \(E\) with \(|E-1/25|\le10^{-76}\), the first-return map \(P\) defined below has a compact invariant set with topological entropy strictly above \(15054/2007527>0.007498\). The evidence is the [two lists of centres](centres), the interval checks and the argument below. The lower bound is per first return, with natural logarithms. The interval is extremely small. Its role is to make the stability margin quantitative.

**Scope.** This is a separate proof format for [Physics Commons 30](https://openrsi.foundation/openrsi-physics/tasks/henon-heiles-chaos/). The construction uses long chains, identity transitions and reflected equations. It does not fit the 200-set submission format. No official score, priority claim, peer review or general threshold in energy is implied.

## Section and return

Let \(x,y\) be positions and \(p_x,p_y\) their velocities. The Hamiltonian is
\[
 H=\tfrac12(p_x^2+p_y^2+x^2+y^2)+x^2y-y^3/3 .
\]
On \(x=0,\ p_x>0\) use coordinates \(z=(y,q)\), where \(q=p_y\), and set
\(p_x(z)=\sqrt{2E-y^2-q^2+2y^3/3}\).
We work in the component containing the origin of the allowed position region. The map \(P\) takes the next crossing with positive velocity in \(x\).

For \(r=\sqrt{x^2+y^2}\) the cubic potential term has magnitude at most \(r^3/3\). At \(r=1/3\) the potential is at least \(7/162>E\). The trajectories of interest stay at \(r<1/3\), with speed below \(3/10\). In fact the potential is nonnegative on this disk. The coordinate \(x\) solves \(x''+(1+2y)x=0\). The coefficient lies between \(1/3\) and \(5/3\). Zeros are simple by uniqueness, and consecutive zeros are separated by at least \(\pi/\sqrt{5/3}\) and at most \(\pi\sqrt3\) by Sturm comparison. Thus the first two zeros after departure define the return with no ambiguity. The map is smooth at every point with positive launch velocity. Reflection of \(x\) followed by time reversal gives
\[
 R(y,q)=(y,-q),\qquad P^{-1}=RPR .
\]

## How to join strips

Write a box as \(B=(z,u,v,w,h)\). Its points are \(z+\alpha u+\beta v\) with \(|\alpha|\le w,\ |\beta|\le h\), for independent column vectors \(u,v\) and positive half-widths \(w,h\). The first coordinate is the exit coordinate. Write \(\widehat B=(Rz,Rv,Ru,h,w)\). The hat exchanges entry and exit.

### Ordinary edges

Let \(B'\) be a target box and write \(F\) for \(P\) in the two local coordinate systems. A sufficient test requires \(F_1\) to lie beyond opposite ends of \([-w',w']\) on the two exit edges, in either order, and \(|F_2|<h'\) on the whole source. These conditions give two equations for \(P(B(\alpha,\beta))=B'(\alpha',\beta')\). The equation \(F_1-\alpha'=0\) has strictly opposite signs on the endpoints of \(\alpha\), uniformly over all other variables. The equation \(\beta'-F_2=0\) has strictly opposite signs on the endpoints of \(\beta'\). A sign reversal of the first equation is harmless.

A verified edge also supplies a relation from \(\widehat{B'}\) to \(\widehat B\). Impose the very same two forward equations in the reversed and reflected variables. Reversibility makes the relation a forward \(P\)-step. The old target entry is now the source exit and the old source exit is the target entry. Thus the equations still have the required endpoint signs. This use of reversal requires no assertion that the whole image of the reflected box is thin.

### The two identity transitions

At the end of a half-path we identify a point of \(B\) with a point of \(\widehat B\) at the same time. To see whether this works for every pair of free coordinates \((\beta,\alpha')\), solve for the source exit and target entry. The matrix \(J=[u,-Ru]\) gives the equation
\[
 (\alpha,\beta')^\top=J^{-1}(Rz-z+Rv\alpha'-v\beta).
\]
For each row \(b\) of \(J^{-1}\) we verify
\[
 |b\cdot(Rz-z)|+h\big(|b\cdot Rv|+|b\cdot v|\big)<w .
\]
Consequently the two equations, written as the left coordinates minus their required values, have opposite endpoint signs. This is where a tiny angle has to be distinguished from zero. The determinant magnitudes exceed \(1.60\,10^{-16}\) and \(2.05\,10^{-17}\), respectively, in the first run. The slope of a displayed orbit plot could not settle these comparisons.

### A simultaneous solution

Take any closed sequence of ordinary, reversed and identity relations. Give each box occurrence its own two coordinates, including repeated occurrences of the same box. Each edge assigns one sign-changing equation to the exit variable of its source and one to the entry variable of its target. Each variable receives exactly one equation. On the product of all coordinate intervals the resulting continuous system therefore has a zero by the [Poincaré–Miranda theorem](https://publikationen.bibliothek.kit.edu/1000042944/3288564#page=47).

For completeness, orient each scalar equation to be negative on the lower face and positive on the upper face. Subtract the vector of equations from the vector of variables and clip each coordinate to its allowed interval. This is a continuous self-map of a compact box. Brouwer gives a fixed point. The strict endpoint signs exclude a fixed coordinate at either endpoint. Clipping is then inactive at the fixed point, which solves all the equations.

### The two words

Call the first anchor \(X\) and let \(Y=\widehat X\). Their central momentum coordinates are less than \(-0.2\) and greater than \(0.2\), respectively. Their radii are less than \(10^{-13}\). The verifier checks the following relations.

| Origin | Ordinary steps to terminal box | At the terminal box | Reflected steps | Destination |
|---|---:|---|---:|---|
| \(X\) | 328 | Identity to the reflected box | 328 | \(Y\) |
| \(Y\) | 325 | Identity to the reflected box | 325 | \(X\) |

The two anchors also pass self-edge checks. One word repeats the \(X\) self-edge 1,306 times. The other traverses the first row and then the second, consuming exactly the same number of \(P\)-steps. After step 656 the words put the point in disjoint anchors. Identity transitions take zero time.

Every choice of \(k\) words closes at \(X\) in the sense of the simultaneous equations. There are \(2^k\) periodic starting points separated by more than \(0.39\) at one of the \(k\) marker times. The closure of the union of these periodic orbits is compact within the section, since every point lies in one of finitely many closed boxes separated from its boundary. Continuity of \(P\) and \(P^{-1}\) makes the closure invariant. The separated-set definition of entropy proves the claim. Other boxes may overlap. The proof only needs the two anchors to separate the words at a common time.

### Reading all waiting times

We can use more of the same verified geometry. Let \(g=328+325=653\). Start the clock at the first identity transition. The next identity transition occurs after 328 reflected steps, any number of self-steps at \(Y\), and 325 forward steps. The following interval has the same minimum length, with the roles of the anchors exchanged. Thus any **even** positive number of successive gaps of lengths at least \(g\) closes at the original transition. The simultaneous existence proof applies with no new edges.

To read the gaps, observe only the magnitude of momentum. [markers.py](markers.py) checks that every identity-transition centre satisfies \(|q|<0.001\), while every other centre, including either anchor, has \(|q|>0.032\). All box radii are below \(10^{-13}\). Reflection preserves \(|q|\). For example, gaps \(653,654\) and \(654,653\) give the same period sum but differ at time 653. One orbit must have near-zero momentum there and the other cannot. This separates them by more than 0.03.

Let \(a_n\) be the number of ordered lists of an even positive number of these gaps with sum \(n\). The transition at time zero is fixed. Any two different lists differ at an intermediate transition time, so there are at least \(a_n\) pairwise separated orbit points for the first \(n\) steps. The same compactness argument applies to all these orbits together. For \(0<x<1\), as an identity of nonnegative sums,
\[
 \sum_{n\ge1}a_n x^n
 =\sum_{m\ge1}\left(\frac{x^g}{1-x}\right)^{2m}.
\]
At \(x=1/s\), where \(s=1007527/1000000\), the right side diverges since the integer test gives \((s-1)s^{g-1}<1\). If the exponential growth rate of \(a_n\) were below \(\log s\), the left side would converge by geometric comparison. The separated-set definition now gives
\[
 h_{\rm top}(P)\ge\log s>\frac{2(s-1)}{s+1}=\frac{15054}{2007527}.
\]
The strict logarithmic inequality follows by differentiation for \(s>1\). The earlier two-word argument remains a simpler lower bound.

## Uniform differential bound

We justify the constant \(10^{14}\) in [bridge.py](bridge.py). All norms below are Euclidean operator norms. At a sampled centre the verifier checks both section speeds above \(0.0101\), position norm below \(0.332\) in the section, and return time between 1 and 7.99. Work within section distance \(10^{-13}\) of the centre. On this ball the launch radicand changes by less than \(2\,10^{-13}\) by direct differentiation. Thus \(p_x>0.01\). The gradient of the radicand has norm below 1.6 there and its second derivative has norm below 4. The launch map to four-dimensional phase space has first and second derivative norms bounded by 100 and \(10^6\), by differentiating its square root.

Write \(\Phi(z,t)\) for the flow from this launch, \(f\) for its vector field and \(D_z\) for derivatives with time held fixed. The linear harmonic oscillator contributes a skew-symmetric matrix to \(Df\). The additional lower-left block is
\[
 2\begin{pmatrix}-y&-x\\-x&y\end{pmatrix}.
\]
Its norm is \(2r\), and the symmetric part of the full Jacobian has norm \(r\). Thus the variational propagator over any forward interval of length at most eight has norm at most \(\exp(8/3)<15\). Also \(\|D^2 f\|\le2,\ \|Df\|\le2,\ \|f\|\le1\) throughout the disk at this energy. The second variational equation and variation of constants give
\[
 \|D_z\Phi\|\le1500,\qquad
 \|D_z^2\Phi\|\le15\cdot10^6+8\cdot15\cdot2\cdot1500^2<6\cdot10^8 .
\]

At the central return time \(T\) the nearby \(x\) differs from zero by at most \(1500\cdot10^{-13}\). For \(|t-T|\le10^{-6}\) the nearby crossing speed stays above \(0.009\), since the difference in velocities at \(T\) has the same bound and the acceleration norm is at most \(r+r^2<1/2\). The interval endpoints have opposite \(x\) signs. The unique root remains the first positive crossing by continuation on the connected parameter ball, since a change in zero order would require a multiple zero or a root crossing the launch. This gives a smooth return time function \(\tau\) on that ball.

Implicit differentiation of \(x(z,\tau(z))=0\) gives \(\|D\tau\|\le 1500/0.009<2\cdot10^5\). For the second derivative, the numerator is bounded by
\[
 M=6\cdot10^8+2(2\cdot1500)(2\cdot10^5)+2(2\cdot10^5)^2
 <9\cdot10^{10}.
\]
Here the mixed flow derivative is bounded by \(2\cdot1500\) and the second time derivative by 2. Hence \(\|D^2\tau\|\le M/0.009\), and the returned coordinates have second derivative norm at most \(M+M/0.009<10^{14}\).

### A uniform interval in energy

Keep all the boxes, frames and centres fixed. Write \(\delta=10^{-76}\). For any fixed launch in any source box, changing \(E\) by at most \(\delta\) alters the launch radicand by at most \(2\delta\). The preceding disk, speed and return-time continuation estimates still hold, since the launch speed exceeds \(0.01\) and the radial barrier exceeds every energy in this interval. More explicitly the launch-speed change is at most \(100\delta\) by the square-root derivative, and the fixed-time flow displacement is at most \(1500\delta\). Add this to the preceding bound of \(1500\cdot10^{-13}\) at time \(T\). Both signs and the speed lower bound \(0.009\) persist throughout the root argument.

The fixed-time parameter derivative has norm at most 1500, since energy affects only the launch. Thus the time derivative with respect to energy has magnitude below \(2\cdot10^5\). The returned section point has energy derivative norm less than \(1500+2\cdot10^5\). Each inverse-frame row has norm less than two, by the verified column lengths below 1.1 and determinant magnitude above 0.9. The maximum coordinate shift is therefore below \(10^6\delta\). This error is uniform over an entire source box. Each ordinary edge checks that its absolute exit and entry margins exceed this quantity. Both interval runs found a minimum margin above \(3.40\cdot10^{-63}\). Identity equations do not involve energy, and reversibility holds at every energy here. This proves the interval claim with the same marker readout. The interval argument does not justify extrapolating to a macroscopically different energy.

## Enclosures and reproducibility

Both routes use [Arb ball arithmetic](https://arxiv.org/abs/1611.02831). Input decimal strings select dyadic centres by taking the Arb midpoint at the precision of each run. Those choices are part of the verifier. It recomputes directions and widths and proves strict inequalities for the resulting boxes. The shooting code only guesses centres.

For time integration let \(B_n\) bound the magnitude of either position's \(n\)-th derivative divided by \(n!\) at any real time. The differential equations give
\[
 B_0=1/3,\quad B_1=3/10,\quad
 (n+1)(n+2) B_{n+2}=B_n+2\sum_{i=0}^n B_i B_{n-i}.
\]
For a time step of length \(d\), use Taylor polynomials of degree \(N\) in position and \(N-1\) in velocity. Taylor's theorem bounds the two remainders by \(B_{N+1}d^{N+1}\) and \((N+1)B_{N+1}d^N\). Step endpoints must have definite signs. Sturm separation prevents an unobserved pair of crossings between endpoints.

* [validated.py](validated.py) and [bridge.py](bridge.py) use 400 bits, order 78 and step \(1/8\). After a numerical root guess, strict sign tests enclose the second crossing. The interval around the guess also contains the zero directly. Between a guess \(c\) and the crossing, \(x''=-(1+2y)x\) has sign opposite to \(x\), so the positive crossing speed is at least the sampled speed at \(c\) throughout that segment. The distance to the root is at most \(|x(c)|/p_x(c)\). The verifier uses four times the upper bound on that ratio. This also accounts for the separate rounding of the bracket endpoints. Each column of \(DP\) is enclosed from a forward difference at displacement \(2^{-154}\), inflated by \(10^{14}2^{-154}/2\) using the differential bound.
* [variational.py](variational.py) uses 448 bits, order 70 and step \(3/32\). It integrates the two first variations directly and brackets the root by bisection and the mean-value theorem. For either variation the derivative majorant starts at \(C_0=C_1=2000\), using the bound 1500 above, and obeys \((n+1)(n+2)C_{n+2}=C_n+4\sum_{i=0}^n B_i C_{n-i}\). A fixed-time variation at the crossing receives the time correction \(d\tau=-dx/p_x\). The section derivative follows by adding \((q,\dot q)d\tau\) to \((dy,dq)\).

For a box radius \(\rho=w\|u\|+h\|v\|\), the error relative to \(P(z)+DP(z)(\alpha u+\beta v)\) is at most \(10^{14}\rho^2/2\). The code multiplies this error by the norm of each target inverse-frame row. It tests the exit coordinate after subtracting the centre offset, the entire entry variation and the error. It tests the entry coordinate after adding both variations and the error. These two routes share the geometric checks and the ball library. They yield [first](bridge.json) and [second](second.json) reports. Displayed ratios are rounded summaries. Only strict interval comparisons decide acceptance.

With Python 3.11 and python-flint 0.8.0 installed, run from this directory.

~~~sh
python -B bridge.py centres --jobs 4 --save-enclosures first-cache.json --report first-run.json
python -B variational.py centres --jobs 4 --save second-cache.json --report second-run.json
python -B inspect_runs.py centres first-cache.json second-cache.json
python -B test_bridge.py
~~~

Each verifier evaluates 653 centre returns. The two terminal boxes need only the identity transitions. The first run checks three trajectories per centre. The second runs one augmented trajectory per centre. All 5,224 scalar intervals overlap in the saved runs. The 27 small tests include damaged frames, non-strict edges, failed identity transitions and mismatched caches. [inspect_runs.py](inspect_runs.py) can also combine two [one-arc](one_arc.py) logs with identical anchor records for diagnostic use. A cache alone cannot establish the interval bounds. No Lean verification is claimed here.

## Teerth Sharma's software on these boxes

[sharma_checks.py](sharma_checks.py) loads Teerth's unmodified modules after checking their file hashes. For [Monodromy](https://github.com/teerthsharma/monodromy/tree/2e5f7d02af56da847c3729735137be863959d76c), the supplied interval Jacobian is the centre estimate enlarged by \(10^{14}\rho\) in every entry. It certified injectivity on 655 source-box checks, including the two repeated anchors. Both terminal systems passed its determinant check. Widening the direction uncertainty to \(10^{-15}\) made both inconclusive.

[Separatrix](https://github.com/teerthsharma/separatrix/tree/c7c5e5891b57d0cacf2aba5391186eb0651c0501) checked whether interval scores distinguish the exit and entry ratios from one, and whether the terminal determinants can be distinguished from zero. Its 1,314 decisions include the deliberately widened controls. Branchcut partitioned the 4,096 twelve-bit marker words. Position alone gives identical anchor-centre readings and a collision lower bound of 4,095 errors for injective labels. Momentum sign separates the words. The entropy argument uses the whole separated boxes. The collision calculation concerns centres only.

For the [diagnostic run](sharma.json), put the original checkouts under ROOT/REPOSITORY/COMMIT and install NumPy, SciPy and mpmath. The scripts do not import third-party solution data.

~~~sh
python -B sharma_checks.py --source ROOT --centres centres --cache first-cache.json --result replay.json
~~~

## Acknowledgments

The task is from [OpenPhysics-Bench, OpenRSI Foundation (2026)](https://huggingface.co/datasets/OpenPhysics-Bench/openphysics-bench). Codex developed the strip argument, software and local replays in response to Sharma's research request.
