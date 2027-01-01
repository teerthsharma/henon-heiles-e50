"""Exact gap counting and separation by a single momentum threshold."""
from validated import A,check
from fractions import Fraction
from math import comb

def count(n,g):
    """Ordered gaps of total length n. The number of gaps is even and positive."""
    if n<0 or g<1:raise ValueError('positive minimum gap required')
    return sum(comb(n-k*g+k-1,k-1) for k in range(2,n//g+1,2))

def rate(g,den=1000000):
    """Find s=1+p/den with (s-1)*s**(g-1)<1, using only integers."""
    if g<=1 or den<2:raise ValueError('no admissible grid')
    lo,hi=0,den
    target=den**g
    while hi>lo+1:
        p=(lo+hi)//2
        if p*(den+p)**(g-1)<target:lo=p
        else:hi=p
    check(0<lo and lo*(den+lo)**(g-1)<target,'insufficient rate resolution')
    return dict(min_gap=g,base=str(Fraction(den+lo,den)),
                entropy_strict_lower=str(Fraction(2*lo,2*den+lo)))

def marker(centre,terminal):
    # Every box has section radius strictly below 1e-13. Reflection preserves
    # the absolute value of the momentum coordinate.
    q=abs(centre[1])
    if terminal:check(q<A('0.001'),'terminal marker')
    else:check(q>A('0.032'),'nonterminal marker')
