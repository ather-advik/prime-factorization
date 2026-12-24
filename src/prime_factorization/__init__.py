from __future__ import annotations

def solve(n):
    if not isinstance(n,int) or n<1: raise ValueError("positive integer required")
    out=[]; p=2
    while p*p<=n:
        e=0
        while n%p==0: n//=p; e+=1
        if e: out.append((p,e))
        p=3 if p==2 else p+2
    if n>1: out.append((n,1))
    return out
