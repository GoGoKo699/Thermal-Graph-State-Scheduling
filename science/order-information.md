# Accessible information in a schedule

A random permutation can have large entropy while being independent of the qubits. The [schedule entropy bound](schedule-entropy.md) alone cannot rule this out. Here the measured object is the **physical output arranged by vertex label**, with all classical scheduling and timing information removed.

Adopt the [sequential source model](model.md). Let Π be the realized permutation, q the log-base-two coherent dimension and ε the global half-trace error bound. Measure all commuting graph stabilizers on the labeled output to obtain Y. One implementation applies the inverse graph controlled-Z circuit followed by X measurements. The measurement is fixed before knowing the schedule and uses one output sample.

## Finite information bound

Suppose every permutation admits a prefix with an induced crossing matching of m edges. Fix one such matching deterministically for each permutation π. Set

```math
f=((1+t)/2)^2,\quad 1/2\lt a\lt f,\qquad
d_0=d(a\Vert 1/2),\quad d_1=d(a\Vert f)
```

using binary relative entropy in nats. Then the mutual information in **bits** satisfies

```math
I(\Pi:Y)\ge
\big(1-\varepsilon-2^q e^{-m d_0}\big)_+
\frac{m d_1}{\ln 2}-1 .
```

The event $`A_\pi`$ is that fewer than am matched edges have both stabilizer signs positive. Let Q denote the ideal thermal law of Y, P the actual marginal and J the joint law of Π and Y. The [matching witness](scheduling-converse.md) gives, for each supported order,

```math
Q(A_\pi)\le e^{-m d_1},\qquad
J(A_\pi\mid\Pi=\pi)\ge1-2^q e^{-m d_0}.
```

Indeed, the ideal positive-pair indicators are independent Bernoulli(f). On the branch with this permutation the Schmidt number is at most $`2^q`$ across the selected prefix. Any specified j pairs pass together with probability at most $`2^{q-j}`$. Expanding the positive exponential moment and optimizing its parameter gives the second inequality without any independence requirement on that branch.

## Keeping the exponential estimate at fixed error

Data processing gives total variation between P and Q at most ε. Replacing Q directly by P in the first estimate would add ε, losing the exponent. Instead define a randomized binary test of a pair (π,y). Count the event only when $`y\in A_\pi`$ and retain it with probability

```math
r(y)=\min\{1,Q(y)/P(y)\}
```

on the support of P. This is a proof device. No knowledge of P or π is required for the **measurement**.

Under J the total discarded probability from this extra filtering is at most $`\sum_y(P(y)-Q(y))_+\le\varepsilon`$. The test therefore succeeds with probability u at least the positive part in the theorem. Under the product of the actual marginals its probability v is at most $`e^{-m d_1}`$, because $`P(y)r(y)\le Q(y)`$ for each y.

Apply relative entropy data processing to these two laws and this same test. In bits, $`I(\Pi:Y)\ge d(u\Vert v)/\ln 2\ge u\log_2(1/v)-1`$ by the binary entropy bound. If v vanishes, so does u and the result is trivial. This proves the bound using a single physically specified measurement for every permutation.

## How much can one infer?

For degree-three edge expanders of expansion h, the [geometry estimate](graph-families.md) allows $`m=\lceil h\lfloor N/2\rfloor/24\rceil`$. Fix $`\sqrt2-1\lt t\lt 1/2`$, $`0\lt \varepsilon\lt 1`$ and $`q=o(N)`$. Take N large at fixed a and only then let a approach one half from above. This gives

```math
\liminf_{N\to\infty}\frac{I(\Pi:Y)}{N}
\ge\frac{(1-\varepsilon)h\,d(1/2\Vert f)}{48\ln 2}>0.
```

The component generator uses logarithmic coherent memory. Its order is a deterministic function of N independent activity flags if a fixed tie rule is used. Thus its order entropy, and even its accessible information optimized over all measurements, is at most $`Nh_2(t)`$ with binary entropy in bits. This matches the linear order of growth.

One can also view Y as excluding orders. Form the list of π for which $`y\in A_\pi`$. Under Q the expected prior probability of that list is at most $`e^{-md_1}`$. By Markov's inequality the prior mass exceeds $`e^{-md_1/2}`$ with Q-probability at most $`e^{-md_1/2}`$. Transferring this one exceptional event to P costs only ε. Hence except with probability at most $`\varepsilon+e^{-md_1/2}+2^qe^{-md_0}`$ the actual order is in a list of exponentially small prior mass. The list itself can contain many permutations. Neither full decoding nor an efficient enumeration algorithm follows.

## Sources and verification

[Watrous, The Theory of Quantum Information](https://cs.uwaterloo.ca/~watrous/TQI/), Chapters 3 and 5, gives the distance and entropy tools. The [preparation comparison](../references/RELATED_WORK.md) and [order entropy argument](schedule-entropy.md) distinguish fixed and flexible orders. The additional inference concerns dependence of a single observable record on the actual schedule, beyond the entropy of the schedule alone.

Run `python3 verification/check_order_information.py` from the repository root with Python 3.10 or later. The check computes the mutual information directly for a toy classical record with a common error symbol. It verifies the filtering step and exhibits the loss from replacing the ideal marginal directly. Successful completion prints PASS. These are finite diagnostics for the [derivation](order-information.md).

[Check script](../verification/check_order_information.py) · [Science map](README.md) · [Overview](../README.md)
