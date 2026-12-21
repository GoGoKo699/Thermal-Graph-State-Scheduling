# Scheduling is a resource: a common test of an order menu

The [cut converse](scheduling-converse.md) alone is not enough for a randomly chosen output order. Even if every ordered branch has a small Schmidt number across its chosen prefix, averaging different branches can obscure which cut was used. We now derive a restriction on the **actual** order choices, without assuming that any ordered branch is individually close to the target.

## Geometry hypothesis

For each permutation $`\pi`$ of the vertex labels, suppose that some prefix cut has an induced crossing matching of size at least $`m`$. The chosen prefix and matching can depend arbitrarily on the permutation. Choose exactly $`m`$ of its edges and write the corresponding projector of the previous argument as $`Q_\pi=Q_{M_\pi}(a)`$, with $`1/2\lt a\lt f=((1+t)/2)^2`$.

For convenience put

```math
d_0=d(a\Vert1/2),\qquad d_1=d(a\Vert f).
```

These constants are strictly positive for the stated range. Every $`Q_\pi`$ is a function of the same commuting stabilizers $`K_v`$. In particular, all of these projectors commute **even when they arise from completely different cuts**. For each fixed order, the target has failure probability at most $`e^{-md_1}`$; every state prepared conditional on that order with memory dimension $`D=2^q`$ has acceptance at most $`D e^{-md_0}`$.

## Finite menu theorem

Let a preparation protocol use a menu $`\mathcal P`$ of $`K`$ different realized orders. Its unconditional state is

```math
\sigma=\sum_{\pi\in\mathcal P}p_\pi\sigma_\pi,
```

where $`\sigma_\pi`$ is the conditional output, including the effect of branch selection. Assume the unconditional accuracy $`T(\sigma,\rho_t)\le\epsilon`$. Consider the common projector

```math
Q=\prod_{\pi\in\mathcal P}Q_\pi .
```

Because the factors commute, $`Q\le Q_\pi`$ for every order, and $`I-Q\le\sum_{\pi}(I-Q_\pi)`$. Consequently,

```math
\begin{aligned}
\mathrm{Tr}(Q\rho_t)&\ge1-K e^{-md_1},\\
\mathrm{Tr}(Q\sigma)
  &=\sum_\pi p_\pi\mathrm{Tr}(Q\sigma_\pi)\\
  &\le D e^{-md_0}.
\end{aligned}
```

Trace distance controls the difference of these two probabilities. Therefore

```math
\boxed{\epsilon+K e^{-m d_1}+2^q e^{-m d_0}\ge1.}
```

Equivalently, whenever the bracket is positive,

```math
q\ge\frac{m d_0+\ln(1-\epsilon-K e^{-m d_1})}{\ln 2}.
```

For fixed temperature $`t\gt\sqrt2-1`$ and error bounded away from one, a subexponential menu $`K=\exp(o(m))`$ requires $`q=\Omega(m)`$. Conversely, if $`q=o(m)`$, then $`K\ge(1-\epsilon-o(1))e^{m d_1}`$. No additional limitation on the apparatus's classical memory or gate operations is used.

The projector $`Q`$ need not be implementable efficiently. Its physical implementability is not assumed as an input resource or as a verification protocol. It is a state-discrimination witness. Commutativity is essential: merely intersecting incompatible tests would not justify the target probability lower bound.

## Actual entropy, not just a large nominal menu

The same calculation applies to any selected subset $`\mathcal P_0`$ of at most $`K`$ orders, not necessarily the full menu. Let their combined probability be $`w=\Pr(\Pi\in\mathcal P_0)`$. Form the product projector only over these orders. On the other order branches its acceptance is at most one. Therefore

```math
w\bigl(1-\min\{1,2^q e^{-m d_0}\}\bigr)
\le \epsilon + K e^{-m d_1}.
```

This weighted version forbids hiding almost all probability on a small set of orders while adding many negligible-probability alternatives.

For example, consider a sequence with $`m\to\infty`$, fixed $`1/2\lt a\lt f`$, fixed $`0\le\epsilon\lt1`$, and $`q=o(m)`$. Choose any constant $`c`$ satisfying $`0\lt c\lt d_1`$ and put $`K=\lfloor e^{cm}\rfloor`$. The inequality implies that every collection of at most this many permutations carries probability at most $`\epsilon+o(1)`$. In particular, the smallest set carrying any prescribed fixed mass strictly larger than $`\epsilon`$ has exponential size.

Let $`\mathcal P_0`$ be the $`K`$ most probable realized orders. All orders outside that set have probability at most $`1/K`$. Hence their contributions to the Shannon entropy of the realized schedule give

```math
\begin{aligned}
H_2(\Pi)
&=\sum_\pi p_\pi\log_2(1/p_\pi)\\
&\ge(1-w)\log_2 K\\
&\ge(1-\epsilon-o(1))\,cm/\ln2 .
\end{aligned}
```

There are two consequences. First, a small coherent-memory protocol must have genuine order entropy $`H_2(\Pi)=\Omega(m)`$, not just exponentially many formal possibilities. Second, if $`H_2(\Pi)=o(m)`$, then $`q=\Omega(m)`$: whenever $`q\ln2\le md_0/2`$, the same weighted estimate enforces the lower bound above on the entropy. These implications hold with an error uniformly bounded by any constant strictly below one. Entropy is in bits; all relative entropies and exponential rates in the proof use natural logarithms.

The entropy constraint concerns the marginal distribution of the **order itself**. It is independent of, and need not equal, the entropy of private controller randomness. The flexible construction has $`H_2(\Pi)\le Nh_2(t)`$ by deterministic dependence on an independent Bernoulli mask. In the [expander example](graph-families.md), this upper and the lower bound have the same linear order in $`N`$ at sublinear coherent memory.

## What the theorem does and does not identify

A mixed state can be generated by a union of low-width ensemble descriptions without having a low-width description for any one common order. The result quantifies the price of using that union. Standard pure-state emitter-width descriptions and mixed-state convex-roof entanglement measures are relevant antecedents, but neither the fixed-cut result alone nor the existence of a percolation ensemble implies the order-entropy theorem. The common diagonal test is the extra step that makes the different order-conditioned cuts comparable.

This is not a complete optimal tradeoff at intermediate linear entropy and memory rates. Nor does it bound the number of bits in a graph description, number of gates, or work of physically routing the emitted qubits. It concerns the information in the selected permutations and the coherent register of this preparation model.
