# A fixed cut witnesses coherent memory

This proof holds for arbitrary preparation instruments in the [model](model.md). It neither assumes Clifford operations nor requires measurements actually to be carried out on the prepared state. The measurements define a mathematical test of the quantum output.

## 1. Extract an induced matching

Fix a cut $`A:B`$ with $`e(A,B)`$ crossing edges on a maximum-degree-$`\Delta`$ graph. Greedily pick a crossing edge $`uv`$ and remove every candidate crossing edge incident to any vertex in the closed neighborhoods $`N[u]\cup N[v]`$. At most $`2\Delta(\Delta+1)`$ candidates, including the selected edge, are removed at each selection. The resulting edges form an induced matching across the cut, of size at least

```math
m\ge\left\lceil\frac{e(A,B)}{2\Delta(\Delta+1)}\right\rceil.
```

The stronger induced condition matters: edges among the selected endpoints on the same side of the cut, as well as additional crossing edges, are forbidden. We can use any desired smaller integer subset of this matching.

## 2. Extract independent thermal Bell pairs

Let $`M`$ denote $`m`$ selected edges and $`R`$ all the other graph vertices. Measure $`Z`$ on all vertices in $`R`$. From their measured bits $`z_w`$, apply a correction to each retained vertex $`u`$:

```math
Z_u^{\sum_{w\in R:w\sim u}z_w}.
```

The measurement and classical corrections are local operations and classical communication across $`A:B`$. On a pure graph state, the corrected result is the graph state of the induced subgraph of retained vertices. Since that subgraph has only the selected edges, it is a product of two-qubit graph states. On the thermal graph state, errors are independent $`Z`$ flips at probability $`(1-t)/2`$. A flip on a $`Z`$-measured qubit does not affect its outcome; retained flips commute with both the correction and the measurement. Thus the corrected thermal output is a product of $`m`$ independent two-qubit thermal graph states. A local Hadamard on the endpoint in $`B`$ turns each graph state into a Bell pair, and the one-pair Bell-basis success probability for testing the ideal Bell state is

```math
f=\left(\frac{1+t}{2}\right)^2.
```

This is larger than one half exactly when $`t\gt\sqrt2-1`$. Each success requires both retained stabilizer signs to be positive. The $`m`$ pair tests are on disjoint retained qubits, so their successes on the target are independent.

## 3. Pull the tests back to the original state

For subsequent comparisons of different cuts, the previous procedure can be described wholly on the original output. Let $`P_z`$ be the projector for a full bit string of the $`Z`$-measurement on $`R`$. For a retained vertex $`u`$ in the pair $`uv`$, conjugating its reduced stabilizer $`X_u Z_v`$ by the correction supplies the sign $`(-1)^{\sum_{w\in R:w\sim u}z_w}`$. On the subspace $`P_z`$ this is exactly the eigenvalue of the omitted factor of the original graph stabilizer $`K_u`$. Indeed, $`K_u`$ commutes with every measured $`Z_w`$ since $`u\notin R`$. Hence the pullback of the corrected Bell-success projector for the edge is

```math
B_{uv}=\frac14(I+K_u)(I+K_v).
```

In detail, multiply the two corrected graph stabilizer projectors, conjugate in the fixed correction branch, and use $`P_z K_u=K_u P_z`$; summing over the complete mutually orthogonal projectors $`P_z`$ yields the displayed identity. The same calculation holds for products of success effects of any subset of the matching. All these effects are projectors, and graph stabilizers commute.

Let $`Q_M(a)`$ be the projection onto the event of at least $`am`$ successes, i.e. at least $`\lceil am\rceil`$. It is a function of the commuting stabilizers. For the target, its acceptance probability is that of $`X\ge am`$ for $`X\sim\mathrm{Binomial}(m,f)`$. This event description will allow comparison of many different schedules by one common test; it does not require physically executing all their incompatible choices of local deletions on a single specimen.

## 4. A robust Schmidt-number tail bound

Suppose a candidate output $`\sigma_\pi`$ has Schmidt number at most $`D`$ across the chosen cut, as it must when it is prepared conditional on the corresponding emission order. The entire deletion and correction procedure is local across that cut, so the state on the $`m`$ resulting pairs still has Schmidt number at most $`D`$. Tracing out any other pairs is local as well.

For a subset of $`j`$ selected pairs, their joint ideal Bell state is a maximally entangled state of local dimension $`d=2^j`$. For a normalized vector of Schmidt rank at most $`D`$, the squared overlap with that state is at most $`D/d`$: in its Schmidt expansion, Cauchy–Schwarz bounds the overlap by $`d^{-1/2}\|s\|_1\le\sqrt{D/d}`$, where the vector of Schmidt coefficients $`s`$ has Euclidean norm one. The result extends by convexity to any state of Schmidt number at most $`D`$. The bound can exceed one, which is harmless. Thus

```math
\Pr_\sigma(\text{all tests in }S\text{ pass})\le D\,2^{-|S|}.
```

Write $`X`$ for the count of successful tests on the candidate, and take $`s>0`$. Expanding the moment generating function in subsets of tests, even though they need not be independent on the candidate, gives

```math
\begin{aligned}
\mathbb E_{\sigma}e^{sX}
&=\sum_{S\subseteq M}(e^s-1)^{|S|}
        \Pr_\sigma(\text{all tests in }S\text{ pass})\\
&\le D\left(\frac{1+e^s}{2}\right)^m.
\end{aligned}
```

Let $`d(x\Vert y)`$ be binary relative entropy in **nats**,

```math
d(x\Vert y)=x\ln\frac{x}{y}+(1-x)\ln\frac{1-x}{1-y}.
```

For $`1/2\lt a\lt f`$, exponential Markov with $`s=\ln(a/(1-a))`$ gives

```math
\mathrm{Tr}(Q_M(a)\sigma_\pi)
\le D e^{-m d(a\Vert1/2)}.
```

For the target the lower-tail Chernoff bound for its binomial count gives

```math
\mathrm{Tr}(Q_M(a)\rho_t)
\ge1-e^{-m d(a\Vert f)}.
```

The integer threshold convention cannot weaken this bound: the failure event is $`X\lt am`$, a subset of the corresponding real-threshold lower-tail event. At $`t=1`$, where $`f=1`$, interpret the positive-failure exponent as infinity. The main finite-temperature results use $`t\lt1`$.

If $`\sigma_\pi`$ itself approximates the target within half trace distance $`\epsilon`$, its acceptance probability differs from the target's by at most $`\epsilon`$. Therefore

```math
2^q=D
\ge\bigl(1-\epsilon-e^{-m d(a\Vert f)}\bigr)
     e^{m d(a\Vert1/2)}.
```

This inequality is nontrivial when the parenthesis is positive. For any fixed positive gap $`f-1/2`$ and any fixed $`\epsilon\lt1`$, it gives $`q=\Omega(m)`$ as $`m`$ grows. The bound is robust in global trace distance, rather than deduced from a discontinuous exact rank measure or the small global ground-state fidelity.

The target and candidate tests treat **all** outputs and do not select accepted preparation trajectories. The test may be imaginary; its LOCC operations are only used to establish the memory bound. The [next result](schedule-entropy.md) handles mixtures which need not individually approximate the target.
