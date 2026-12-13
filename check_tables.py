"""Independently verify and typeset the finite tables. No search routines imported."""
from itertools import product
from pathlib import Path
import json
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).parent
def decode(x,b,d):
    return [(x//b**j)%b for j in reversed(range(d))]
def encode(x,b):
    a=0
    for v in x:a=a*b+v%b
    return a
def structure(tag):
    kind,b,d=tag.split('-'); b=int(b);d=int(d)
    if kind=='all':S=list(range(b**d))
    elif kind=='unit':S=[i for i in range(4**d) if any(v&1 for v in decode(i,b,d))]
    else:
        assert kind=='split'
        S=list(range(b**(d//2),b**d))
    return kind,b,d,S
def diff(x,y,b,d):return encode([i-j for i,j in zip(decode(x,b,d),decode(y,b,d))],b)
def trans(x,kind,b,d):
    y=decode(x,b,d);z=[]
    dims=[d//2,d//2] if kind=='split' else [3]*(d%2)+[2]*((d-3*(d%2))//2)
    for m in dims:
        z+=y[1:m]+[y[0]+y[1]]
        y=y[m:]
    assert not y
    return encode(z,b)
def check():
    tables=json.loads((here/'tables.json').read_text())
    kinds=['all-2-4','all-2-5','all-2-6','all-2-7','all-4-2','all-4-3','unit-4-2','unit-4-3','split-2-4','split-2-6']
    assert set(tables)=={tag+':'+str(a) for tag in kinds for a in ((2,) if tag.startswith('all') else (1,2))}
    out=[]
    for tag in kinds:
        kind,b,d,S=structure(tag)
        assert sorted(diff(0,x,b,d) for x in S)==S
        for part in ((2,) if kind=='all' else (1,2)):
            f=tables[tag+':'+str(part)]
            assert sorted(f)==list(range(len(S)))
            cycle=[];j=0
            for _ in S:cycle.append(S[j]);j=f[j]
            assert j==0 and sorted(cycle)==S
            B=[trans(x,kind,b,d) for x in cycle]
            C=[trans(x,kind,b,d) for x in B]
            if part==1:families=[[cycle]]
            else:families=[[cycle,B],[cycle,C,B],[cycle,B,cycle,B],[cycle,B,cycle,C,B]]
            for rows in families:
                for a,c in zip(rows,rows[1:]+[cycle[1:]+cycle[:1]]):
                    assert sorted(a)==S
                    assert sorted(diff(x,y,b,d) for x,y in zip(a,c))==S
            out.append((tag,part,cycle))
            print(tag,'length',len(S),'row counts',','.join(str(len(v)) for v in families),'PASS')
    return out
if __name__=='__main__':check()

