"""Check thinning and information data processing on a toy order channel."""
from math import log2

# Order i returns i or a common extra symbol. The ideal law lacks that symbol.
for n in (4,16,64):
    q=[1/n]*n+[0]
    delta=.2
    p=[(1-delta)/n]*n+[delta]
    cond=[[float(i==j)*(1-delta) for j in range(n)]+[delta] for i in range(n)]
    u=v=mi=raw=0
    for i in range(n):
        for j in range(n+1):
            w=cond[i][j]
            if w:
                mi+=w*log2(w/p[j])/n
            if i==j or j==n:
                retain=min(1,q[j]/p[j])
                u+=w*retain/n
                v+=p[j]*retain/n
                raw+=p[j]/n
    assert abs(u-(1-delta))<1e-12 and v<=1/n+1e-12
    assert raw>1/n
    assert abs(mi-(1-delta)*log2(n))<1e-11
    assert mi>=u*log2(1/v)-1
    print(n,mi,raw,v)
print('PASS')
