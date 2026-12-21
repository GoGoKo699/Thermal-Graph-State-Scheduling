# Thermal graph states and flexible preparation

The Gibbs state in the [model](model.md) is exactly

```math
\rho_t=2^{-N}\prod_{v\in V}(I+tK_v)
=U_G\left[\bigotimes_v\frac{I+tX_v}{2}\right]U_G^\dagger.
```

Indeed, $`K_v=U_G X_v U_G^\dagger`$, and the Gibbs partition function factors as $`(2\cosh(\beta J))^N`$. Equivalently, independent $`Z`$ errors of probability $`(1-t)/2`$ act on the pure graph state. The $`K_v`$ eigenvalues in $`\rho_t`$ are independent signs with positive probability $`(1+t)/2`$.

## A component ensemble

For every vertex,

```math
\frac{I+tX}{2}
=t|+\rangle\langle+|
+\frac{1-t}{2}(|0\rangle\langle0|+|1\rangle\langle1|).
```

Independently sample each vertex active with probability $`t`$, forming $`S\subset V`$. For inactive vertices $`v\notin S`$, sample a fair bit $`z_v`$. Before applying $`U_G`$, the active vertices are $`|+\rangle`$, the others $`|z_v\rangle`$.

Each $`CZ`$ between two inactive vertices contributes only an irrelevant scalar phase. One with exactly one inactive endpoint acts as the corresponding known $`Z`$ on the active endpoint when the inactive bit is one. The other edges form the induced active graph $`G[S]`$. Consequently the ensemble member is a product of the computational-basis states at inactive vertices and one pure graph state for each connected active component, with known local Pauli byproducts. Averaging over the mask and the inactive bits reproduces $`\rho_t`$ exactly.

This decomposition uses the same thermal percolation principle underlying earlier classical simulation of measurement-based quantum computation, e.g. [Barrett et al., Phys. Rev. A 80, 062328 (2009)](https://doi.org/10.1103/PhysRevA.80.062328). The use here is to physically produce the unconditional quantum state in a schedule selected from that ensemble, not just to simulate measurement outcomes.

## A hard cap from an exponential cluster tail

Suppose uniformly over the graph family that the open-component size at any vertex obeys

```math
\Pr(|C(v)|\ge k)\le A e^{-bk},
\qquad b>0,
```

where an inactive vertex has size zero and $`A,b`$ are constants. The largest active component $`M`$ satisfies

```math
\Pr(M\ge k)\le NAe^{-bk}.
```

For $`0\lt\epsilon\lt1`$, choose a positive integer cutoff

```math
k=\max\left\{1,\left\lceil\frac{\ln(NA/\epsilon)}{b}\right\rceil\right\}.
```

If $`k\gt N`$ the trivial $`N`$-qubit cap is enough. Use the following unconditional algorithm.

1. Sample the active mask and inactive basis bits. Find the active components and check the cutoff.
2. In a fixed canonical ordering of the active components, initialize its at most $`k`$ qubits in $`|+\rangle`$, apply all $`CZ`$ on its internal edges and the known neighbor-bit $`Z`$ corrections, and emit that entire component. No operation on another component is needed before emitting it.
3. Emit the inactive vertices in a predetermined order with their sampled basis states. Every label is emitted once.
4. If the sampled mask has an oversized component, instead emit a fixed product state at all labels, in a canonical order. Do so on every such run; there is no postselection.

One can emit inactive vertices first or last; all corrections are known from the sample. The realized order can be a deterministic function of the active mask alone, including the fallback decision. Only the computational-basis states and Pauli corrections depend on the inactive-bit sample.

The hard peak coherent memory is at most $`\max\{1,k\}`$ qubits, including the live component. Only a fraction at most $`\epsilon`$ of ensemble weights are replaced. If the target and algorithm outputs are coupled by the same mask and bit samples, convexity of trace distance gives $`T(\sigma,\rho_t)\le\Pr(\text{fallback})\le\epsilon`$.

The graph families in the [application](graph-families.md) furnish such tails. The resulting coherent memory is $`O_t(\log(N/\epsilon))`$. If the cutoff is omitted and the entire random component is prepared on every run, the output is exact, with expected peak $`O_t(\log N)`$, but no logarithmic worst-case hard cap follows for that exact protocol. The all-active event, although rare, is included.

## Planar components: a smaller live register

For a planar active component on $`s`$ vertices, there is a separator $`W`$ of size $`O(\sqrt{s})`$, leaving two disjoint vertex sets of size at most $`2s/3`$ and no edges between them (the [Lipton–Tarjan planar separator theorem](https://doi.org/10.1137/0136016)).

Prepare the separator qubits first. Retain them while preparing and emitting one of the smaller regions recursively, applying every edge to the held separator before emitting its incident region vertex. Then process the second region and finally emit the separator qubits. Edges internal to each separator are applied when the separator is initialized; each other edge is applied when its second endpoint is prepared, before either endpoint leaves. No emitted qubit is accessed again.

More precisely, this recursion produces a stack of held separators. If $`s_0=s,s_{j+1}\le2s_j/3`$, then the live register along a branch is bounded by

```math
c\sum_{j\ge0}\sqrt{s_j}+O(1)=O(\sqrt{s}).
```

The actual emission order is the recursive output order (separators are emitted after their descendants). It need not coincide with the order of initialization. The recursion can be selected deterministically from the known component, with ties settled by labels. Each edge gets its $`CZ`$ exactly once; the neighbor-bit corrections commute with these gates and can be applied before emission.

Combining with the cutoff above yields $`O_t(\sqrt{\log(N/\epsilon)})`$ peak live qubits for planar graphs, and $`O_t(\sqrt{\log N})`$ expected peak for the exact untruncated preparation.

## Charged operations and schedule entropy

For bounded degree, the ordinary component algorithm uses $`N`$ fresh output qubits across the whole run, at most $`|E|`$ controlled-$`Z`$ gates and $`O(N)`$ one-qubit Clifford operations. The planar recursion uses the same gate bound, not one repeated set of graph edges per recursive level. The fallback needs only product preparations. The classical record stores the sampled mask, basis bits and graph/component lists; a sparse graph and those lists require $`O(N)`$ entries, or $`O(N\log N)`$ bits for arbitrary vertex-label encodings. Finding components needs $`O(N+|E|)`$ elementary graph operations; a separator implementation can add classical preprocessing. There is no supplied state-preparation oracle, quantum data-loading assumption, or measurement postselection.

We assume the graph and temperature are known and the independent classical Bernoulli draws can be sampled. If only finite-precision Bernoulli probabilities are available, choose an individual probability error at most $`\eta/N`$; a coupling union bound gives at most $`\eta`$ additional total error, with $`O(\log(N/\eta))`$ random bits per draw for binary rounding. Ideal Clifford gates are sufficient once the classical sample is generated.

Since the order depends only on the binary active mask,

```math
|\mathrm{supp}(\Pi)|\le2^N,
\qquad H_2(\Pi)\le N h_2(t),
```

where $`h_2`$ is binary entropy in bits. No need to communicate the full mask to recipients; the emitted qubits have their classical labels. These bounds count actual realized permutations rather than all nominal hardware modes. The [schedule converse](schedule-entropy.md) shows that exponentially many genuine choices, and extensive order entropy on expander families, are necessary if the coherent memory is sublinear in the graph's cut scale.
