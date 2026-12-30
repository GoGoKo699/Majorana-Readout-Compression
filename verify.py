"""Exhaustive integer tests of signed intersections and retention."""
from math import comb, exp
from itertools import combinations
for n in range(2,26):
    N=2*n
    for k in range(2,n+1,2):
        for l in range(N+1):
            a=sum((-1)**j*comb(l,j)*comb(N-l,k-j) for j in range(k+1))
            b=comb(N,k)
            assert abs(a/b) <= exp(-k*min(l,N-l)/(16*N))+1e-13
            if n <= 5:
                direct=sum((-1)**sum(i<l for i in S) for S in combinations(range(N),k))
                assert direct==a
            if l in (0,N):
                assert a==b
        for q in range((n+1)//2,n):
            keep=comb(2*q,k)/comb(N,k)
            if n-q>=2:
                assert keep>=exp(-8*k*(n-q-1)/n)
print("PASS fixed-degree signs, both parity endpoints and mode retention")
