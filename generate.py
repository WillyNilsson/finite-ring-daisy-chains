"""Finite witness generator. A row is a triple (source, successor, difference).
No numerical optimization or third-party modules. Python 3.12."""
import itertools,random,time,json,sys
def setup(name):
    kind,b,d=name.split('-')
    b=int(b);d=int(d)
    zero=(0,)*d
    G=list(itertools.product(range(b),repeat=d))
    if kind=='all':S=G
    elif kind=='unit':S=[x for x in G if any(i%2 for i in x)]
    elif kind=='split':S=[x for x in G if any(x[:d//2])]
    else:raise ValueError(name)
    def sub(y,x):return tuple((a-c)%b for a,c in zip(y,x))
    def t2(x,y):return (y,(x+y)%b)
    def t3(x,y,z):return (y,z,(x+y)%b)
    def T(x):
        if kind=='split':return (t2 if d==4 else t3)(*x[:d//2])+(t2 if d==4 else t3)(*x[d//2:])
        if d%2==0:return sum([t2(*x[i:i+2]) for i in range(0,d,2)],())
        return t3(*x[:3])+sum([t2(*x[i:i+2]) for i in range(3,d,2)],())
    return S,sub,T
def search(name,part,seed,limit):
    S,sub,T=setup(name)
    rand=random.Random(seed)
    n=len(S);idx={v:i for i,v in enumerate(S)}
    bases=[T(x) if part==2 else x for x in S]
    if part==2:assert {sub(x,b) for x,b in zip(S,bases)}==set(S)
    choices=[];mask=[0]*(3*n);arrow={}
    for i,x in enumerate(bases):
        for j,y in enumerate(S):
            if i==j: continue
            k=idx.get(sub(y,x))
            if k is None:continue
            u=1<<len(choices)
            mask[i]|=u;mask[n+j]|=u;mask[2*n+k]|=u
            choices.append((i,j,k))
            arrow[i,j]=u
    sol=[-1]*n;pred=[-1]*n
    calls=0
    def choose(unset,available,l):
        nonlocal calls
        calls+=1
        if l==0:return True
        if calls>=limit:return False
        candidates=None;best=n+1;k=unset
        while k:
            bit=k&-k;u=bit.bit_length()-1;k-=bit
            c=mask[u]&available
            a=c.bit_count()
            if a<best:
                if not a:return False
                best=a;candidates=c
                if a==1:break
        order=[]
        while candidates:
            z=candidates&-candidates
            order.append(choices[z.bit_length()-1])
            candidates-=z
        rand.shuffle(order)
        for x,y,z in order:
            new=available&~(mask[x]|mask[n+y]|mask[2*n+z])
            sol[x]=y;pred[y]=x
            if l>2:
                p=x;q=y
                while pred[p]!=-1:p=pred[p]
                while sol[q]!=-1:q=sol[q]
                new &= ~arrow.get((q,p),0)
            if choose(unset^((1<<x)|(1<<(n+y))|(1<<(2*n+z))),new,l-1):return True
            pred[y]=sol[x]=-1
            if calls>=limit:return False
        return False
    ok=choose((1<<(3*n))-1,(1<<len(choices))-1,n)
    return (sol if ok else None),calls
def cases():
    aa=['all-2-'+str(i) for i in range(4,8)]+['all-4-2','all-4-3']
    bb=['unit-4-2','unit-4-3','split-2-4','split-2-6']
    return [(v,2) for v in aa]+[(v,r) for v in bb for r in [1,2]]
if __name__=='__main__':
    items={};clock=time.monotonic()
    for name,r in cases():
        for seed in range(8):
            sol,calls=search(name,r,seed,10000 if name!='all-2-7' else 12000)
            print(name,r,seed,calls,round(time.monotonic()-clock,3),bool(sol),flush=True)
            if sol:
                items[name+':'+str(r)]=sol;break
        with open("tables.json",'w') as f:json.dump(items,f,separators=(',',':'),sort_keys=True)

