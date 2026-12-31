# Crossing early or keeping modes for a later question

Two labs receive one arbitrary parity-preserving state of $`n`$ modes each. Before the question they run a randomized fixed parity-preserving Gaussian circuit with free local gates, local vacuum ancillas and at most $`g\le n`$ crossing two-mode gates. Each lab keeps $`q\le n`$ modes and records occupations of all others. After the question, arbitrary joint binary decoding of both memories with the complete classical record is free.

For a crossing observable $`P_{ab}=i\gamma_a\gamma_b`$, with $`a`$ on the left and $`b`$ on the right, require a sign with mean $`V\,\mathrm{Tr}(\rho P_{ab})`$ on every input for every question. The best common visibility satisfies

```math
V_*=\Theta\!\left(\min\{1,(\sqrt g+q)/n\}\right).
```

The endpoints are exactly zero at $`g=q=0`$ and one at $`q=n`$. In particular a single stored mode per lab and one early crossing both give order $`1/n`$. The resource comparison concerns one late question, not simultaneous estimates on repeated inputs.

## Why arbitrary decoding still obeys a square sum

Use the two equiprobable eigenspace states $`(I\pm P_{ab})/D`$, $`D=2^{2n}`$. Denote their output trace distance, including the transcript and circuit randomness, by $`d_{ab}`$. For a fixed circuit the occupation branches have single Kraus operators $`K_z`$ into the two memories. Omit zero branches and put

```math
w_z=\mathrm{Tr}(K_z^\dagger K_z)/D,\qquad
\sigma_z=K_z^\dagger K_z/(Dw_z).
```

By the trace norm of a block diagonal matrix and polar decomposition,

```math
V\le d_{ab}=\mathbb E_z\|\sqrt{\sigma_z}P_{ab}\sqrt{\sigma_z}\|_1 .
```

The expectation includes the circuit draw and weights $`w_z`$. This step optimizes each question separately. There is no requirement that optimal decoders for different questions commute.

**Classical part.** Each $`\sigma=\sigma_z`$ is Gaussian. Before projection of the ancilla inputs onto vacuum it comes from evolving the recorded Fock state and a maximally mixed memory backwards, followed by normalization. Gaussian closure under occupation projections is given by [Bravyi](https://arxiv.org/abs/quant-ph/0404180). Let $`C_{ab}=\mathrm{Tr}(\sigma P_{ab})`$. Then

```math
\|C\|_F^2\le4g.
```

To see this, refine the memory identity into all occupation projectors **only for this scalar bound**. The normalized effects form a convex decomposition of $`\sigma`$ into pure Gaussian states. A backwards crossing gate multiplies Schmidt rank across the cut by at most four. Group its even expansion by the four right-mode Majorana monomials, absorbing prefix parity strings into the left operators. The initial Fock outcome is a product, and local vacuum contractions cannot raise rank. Hence rank is at most $`4^g`$. By the [modewise Gaussian decomposition](https://arxiv.org/abs/quant-ph/0404176), each entangled mode pair contributes a factor two to Schmidt rank and at most two to the squared cross-covariance norm. Convexity gives the bound after forgetting the refinement.

**Memory part.** A Gaussian state in canonical coordinates is a product of single-mode occupation mixtures. Its rank is at most $`2^{2q}`$ because the two memories together have that dimension. Thus at most $`2q`$ canonical modes have genuinely mixed occupations. Let $`Q`$ project in the real Majorana space onto those directions, of dimension at most $`4q`$. Put $`u_j=\|Qe_j\|`$ for the original coordinate vectors.

Compress $`P_{ab}`$ to the support of $`\sigma`$. Terms containing one Majorana from a fixed pure mode vanish between the same fixed occupations. The part wholly on the pure modes is a scalar. The remaining part is the antisymmetrized bilinear

```math
B_{ab}=\tfrac i2[\gamma(Qe_a),\gamma(Qe_b)],\qquad
\|B_{ab}\|\le u_a u_b.
```

Indeed use $`P_{ab}=i[\gamma_a,\gamma_b]/2`$ and $`\|\gamma(v)\|=\|v\|`$. Subtracting the scalar expectation leaves $`B_{ab}-\mathrm{Tr}(\sigma B_{ab})I`$ on the support. Hölder's inequality gives

```math
\|\sqrt\sigma P_{ab}\sqrt\sigma\|_1\le |C_{ab}|+2u_a u_b .
```

The two sums of $`u_j^2`$ over the labs add to $`\mathrm{rank}(Q)\le4q`$. Thus the Frobenius norm of the second term is at most $`4q`$ by the arithmetic-geometric mean inequality. Taking the triangle inequality before averaging branches proves

```math
\sum_{a,b}d_{ab}^2\le (2\sqrt g+4q)^2 .
```

There are $`4n^2`$ requested pairs. The bound charges no gates to the joint decoder.

## Keeping random subspaces

Let $`N=2n`$. With no crossings, independently retain a Haar random $`2q`$-dimensional Majorana subspace on each side by local rotations. Ignore other records. When queried, measure the bilinear of the two normalized projections of the requested axes. A zero projection can give a fair sign. For projector $`P`$ on either side,

```math
\mathbb E\frac{Pe_a}{\|Pe_a\|}=e_a\,\mathbb E\|Pe_a\|
```

by rotational symmetry. Local independence therefore gives exactly the required response for every state. For $`q\ge1`$, $`Z=\|Pe_a\|^2`$ has mean $`2q/N`$ and second moment $`2q(2q+2)/(N(N+2))`$ by spherical moments. Thus $`(\mathbb E\sqrt Z)^2\ge(\mathbb E Z)^3/\mathbb E Z^2\ge q/(2n)`$ by Hölder. At full storage the projections are identities.

## Spending crossings before the question

For $`g\ge1`$, take the first $`g`$ vectors $`u_j,v_j`$ of independent Haar orthogonal frames in the two labs. Only these vectors are prescribed, so the unused axes allow determinant-positive completion. Locally move each selected axis to a separate mode. With one crossing two-mode Gaussian rotation per pair, map each commuting $`i\gamma(u_j)\gamma(v_j)`$ to an occupation sign $`s_j`$. A real orthogonal rotation of the four Majoranas can put the two specified axes on one mode with the required orientation. Ignore other reports and, if necessary, retain dummy local vacuum modes.

Return the majority of $`s_j\,\mathrm{sign}(u_{ja}v_{jb})`$, with fair ties. Expand majority in multilinear characters of its input signs. Its constant coefficient vanishes. A term involving $`k`$ signs has Majorana degree exactly $`k`$ on each side by orthonormality, with coefficients given by minors. Reflecting any original coordinate other than the requested one preserves the frame law and all decoding signs. This cancels every term involving that coordinate after averaging. Only the linear terms can survive, and they give precisely $`P_{ab}`$ times

```math
\mathbb E\left|\sum_{j=1}^g \xi_j\right|\,(\mathbb E|u_{1a}|)^2 ,
```

where $`\xi_j`$ are independent fair signs used to compute the Fourier coefficients. Indeed all linear coefficients are equal and their sum is the expectation of majority times the sum. The signs of the actual measurement need no independence assumption. The second and fourth moments of the sign sum are $`g`$ and $`3g^2-2g`$. For the sphere coordinate they are $`1/N`$ and $`3/[N(N+2)]`$. The same Hölder bound gives visibility at least $`\sqrt{g/3}/(3N)`$. Choosing the better strategy proves the claimed order.

## Relation to the two measurement problems

The [instrument trace norm](https://github.com/GoGoKo699/Majorana-Readout-Compression/blob/de74a2f48146e44fd4eb7b7b69421c00ea9e9f2c/science/result.md) accounts for access to the retained modes. The [occupation cut bound](https://github.com/GoGoKo699/Fermionic-Correlation-Readout/blob/e2c9c49194b8deca0d805f6a1cefe88ef561fd04/science/converse.md) controls the scalar part. The separation into mixed and fixed canonical modes allows both bounds to hold for one encoding. [McNulty, Calegari and Oszmaniec](https://arxiv.org/abs/2402.19349) analyze simultaneous unsharp Majorana measurements. Here the question set is restricted to crossing pairs, with a gate budget and later access to quantum memories.

## Reproducing the example

Run `python3 verification/check_crossing_visibility.py` from the repository root. The [check](../verification/check_crossing_visibility.py) tests finite identities used above. The proof gives the asymptotic or uniform guarantee.

This derivation combines the [first model](https://github.com/GoGoKo699/Majorana-Readout-Compression/tree/de74a2f48146e44fd4eb7b7b69421c00ea9e9f2c/science) and the [second model](https://github.com/GoGoKo699/Fermionic-Correlation-Readout/tree/e2c9c49194b8deca0d805f6a1cefe88ef561fd04/science). See the [guided application](../learning/MILESTONES.md) and [overview](../README.md).
