# A fermionic observable chosen after compression

Let $\gamma_1,\ldots,\gamma_{2n}$ act on n modes with Hilbert dimension $D=2^n$. They are Hermitian, square to identity and anticommute in distinct positions. For even $2\le k\le n$, consider every observable

```math
 G_S=i^{k(k-1)/2}\prod_{j\in S}\gamma_j,\qquad |S|=k,
```

where the product is in increasing order. These Hermitian unitaries have outcomes ±1.

Before learning S, a device encodes **one** unknown state into q qubits and an unrestricted classical record. Its later binary measurement may depend on both S and that record. Define V to be the largest common visibility such that, for every S and every input density matrix $\rho$, the returned sign has mean $V\,\mathrm{Tr}(\rho G_S)$. This includes arbitrary inputs on the mode Hilbert space and arbitrary channels. For parity-superselected inputs the same optimum applies since a preliminary parity dephasing preserves the desired statistics for all states.

## The cost of waiting

At $q=n-1$ one can read all even products perfectly. At $\lceil n/2\rceil\le q\le n-1$,

```math
 -\ln V=\Theta\!\left(\frac{k(n-q-1)}n\right),
```

with absolute constants and with both sides zero at the top endpoint. For any fixed desired visibility strictly between zero and one, the greatest possible number of saved qubits is therefore $\Theta(n/k)$, including memory budgets below the displayed range by monotonicity. At growing degree a constant retained fraction below one loses all contrast, even with unlimited classical records.

For example, with k the nearest allowed even number to $\sqrt n$, one may discard a constant times $\sqrt n$ qubits and keep a nonzero common visibility. Saving $n^{2/3}$ qubits forces the visibility down exponentially in $n^{1/6}$. No claim is made that the exponent is sharp at small quantum memory or that many independent copies are optimally handled by repeating this procedure.

[Instrument proof and protocols](result.md) · [Relation to joint measurements](../references/README.md)
