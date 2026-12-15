
import json,sys,itertools
def load(p):
    d=json.load(open(p))
    M=d.get("matrix") or d.get("colours")
    return d["r"] if "r" in d else 6, M
def alpha_le(adjmask,n,k):
    # returns max independent set size using simple recursion with bound (own implementation: complement-clique via greedy colouring-free B&B)
    best=0
    full=(1<<n)-1
    # independent set in G == clique in complement; comp[v]=~adj[v]
    comp=[ (full & ~adjmask[v]) & ~(1<<v) for v in range(n)]
    sys.setrecursionlimit(10000)
    def rec(R,P):
        nonlocal best
        if P==0:
            best=max(best,R); return
        if R+bin(P).count("1")<=best: return
        while P:
            if R+bin(P).count("1")<=best: return
            v=(P&-P).bit_length()-1
            rec(R+1,P&comp[v])
            P&=~(1<<v)
    rec(0,full)
    return best
for p in sys.argv[1:]:
    r,M=load(p); n=len(M)
    ok=True; info=[]
    for i in range(n):
        assert M[i][i]==-1 and all(0<=M[i][j]<r for j in range(n) if j!=i)
        for j in range(n): assert M[i][j]==M[j][i]
    for c in range(r):
        adj=[0]*n; e=0
        for i in range(n):
            for j in range(n):
                if i!=j and M[i][j]==c: adj[i]|=1<<j
        e=sum(bin(a).count("1") for a in adj)//2
        a=alpha_le(adj,n,6)
        info.append((e,a))
        if a>6: ok=False
    print(p.split("/")[-1],"n=",n,"r=",r,"BALANCED" if ok else "NOT", "edges/alpha per colour:",info)
