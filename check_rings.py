#!/usr/bin/env python3
"""Actual cycles on nonsplit additive quotients and triangular matrix rings.
Only additive operations and the residue test for units are needed.
"""
from check_tables import check, trans, structure, decode
from itertools import product
from hashlib import sha256
import contextlib,io
if not __debug__:raise RuntimeError('Assertions required')
with contextlib.redirect_stdout(io.StringIO()):
    tables={(k,i):A for k,i,A in check()}
def table(name,r):
    kind,b,d,S=structure(name)
    if r==1:return [[tuple(decode(x,b,d)) for x in tables[name,1]]]
    A=tables[name,2]
    P=[trans(x,kind,b,d) for x in A]
    Q=[trans(x,kind,b,d) for x in P]
    rows=[A,P]*(r//2) if r%2==0 else [A,P]*((r-3)//2)+[A,Q,P]
    return [[tuple(decode(x,b,d)) for x in row] for row in rows]
def mult(a,b,d):
    # F_4 and F_8 with modulus x^d+x+1
    v=0
    while b:
        if b&1:v^=a
        a<<=1
        if a>=1<<d:a^=(1<<d)|3
        b>>=1
    return v
def field(d,r):
    q=2**d
    G=[1]
    for _ in range(q-2):G.append(mult(G[-1],2,d))
    assert sorted(G)==list(range(1,q))
    # steps in exponents, sum 1 mod q-1, none zero
    steps=([1] if r%2 else [2,-1])+[1,-1]*((r-1)//2)
    assert len(steps)==r and sum(steps)==1
    return [[tuple(decode(G[(j+sum(steps[:i]))%(q-1)],2,d)) for j in range(q-1)] for i in range(r)]
def pack(xs,rows,fn=lambda x,y:x+y):
    assert len(xs)==len(rows)
    return [fn(x,rows[i][j]) for j in range(len(rows[0])) for i,x in enumerate(xs)]
def cycle(name,L,mods,test):
    S={x for x in product(*(range(m) for m in mods)) if test(x)}
    assert len(L)==len(S) and set(L)==S
    diff=[tuple((a-b)%m for a,b,m in zip(x,y,mods)) for x,y in zip(L,L[1:]+L[:1])]
    assert set(diff)==S
    print(name,len(S),"including wrap",diff[-1],"sequence",sha256(repr(L).encode()).hexdigest())
# GR(2^k,d) has additive group (Z/2^k)^d, with units all vectors
# having a nonzero reduction mod 2. Carry is computed modulo 2^k.
for d in [2,3]:
    for k in [2,3,4,5]:
        if k%2:A=field(d,1)[0];m=2
        else:A=table(f"unit-4-{d}",1)[0];m=4
        while m<2**k:
            A=pack(A,table(f"all-4-{d}",len(A)),lambda x,y:tuple(i+m*j for i,j in zip(x,y)))
            m*=4
        cycle(f"GR({m},{d})",A,[m]*d,lambda v:any(t%2 for t in v))
# UT_2 over binary fields. Coordinates are upper-left, upper-right, lower-right.
for d in [2,3]:
    A=table(f"split-2-{2*d}",1)[0]
    A=pack(A,field(d,len(A)))
    cycle(f"UT2(F{2**d})",A,[2]*(3*d),lambda v:any(v[:d]) and any(v[-d:]))
# UT_3(F4), coordinates a11,a12,a22,a33,a13,a23.
A=table("split-2-4",1)[0]
for _ in range(2): A=pack(A,field(2,len(A)))
A=pack(A,table("all-2-4",len(A)))
cycle("UT3(F4)",A,[2]*12,lambda v:any(v[:2]) and any(v[4:6]) and any(v[6:8]))
# F4[epsilon] x F8[epsilon] x Z/9, epsilon^2=0 in each ring.
# (integer part mod 9, first binary residue, second binary residue, both radicals)
A=[(1,),(2,)]
for d in [2,3]: A=pack(A,field(d,len(A)))
A=pack(A,table("all-2-5",len(A)))
A=pack(A,[[(j,) for j in (0,1,2)] if i%2==0 else [(j,) for j in (0,2,1)]
          for i in range(len(A))],lambda x,y:(x[0]+3*y[0],)+x[1:])
cycle("dual F4 x dual F8 x Z/9",A,[9]+[2]*10,lambda v:v[0]%3 and any(v[1:3]) and any(v[3:6]))
# Explicit obstruction beyond the stated class.
GL=[u for u in product(range(2),repeat=4) if (u[0]*u[3]-u[1]*u[2])%2]
def even(A):
    V=[(1,0),(0,1),(1,1)]
    f=[V.index(((A[0]*x+A[1]*y)%2,(A[2]*x+A[3]*y)%2)) for x,y in V]
    return sum(f[i]>f[j] for i,j in [(0,1),(1,2),(0,2)])%2==0
assert len(GL)==6 and sum(map(even,GL))==3
for x,y in product(GL,repeat=2):
    if tuple(a^b for a,b in zip(x,y)) in GL:assert even(x)==even(y)
print("M2(F2) obstruction: every admissible step preserves parity")
