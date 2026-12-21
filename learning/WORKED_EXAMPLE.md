# Worked example: a five-vertex path

Take the labeled path $`1-2-3-4-5`$, with controlled-Z gates along its
four edges. Fix any allowed parameter $`t`$; for illustration one can
choose $`t=0.45`$. Each site independently has an active plus-state
preparation with probability $`t`$, or an inactive fair computational-basis
preparation with probability $`1-t`$.

## One ensemble branch

Suppose the active set is $`\{1,2,4\}`$. Sites 3 and 5 are inactive,
and suppose their sampled bits are 1 and 0, respectively.

| Vertex | Initial state | Effect of adjacent gates to inactive vertices |
|---|---|---|
| 1 | $`\lvert+\rangle`$ | No known phase |
| 2 | $`\lvert+\rangle`$ | $`Z_2`$ from site 3 |
| 3 | $`\lvert1\rangle`$ | Stays the same |
| 4 | $`\lvert+\rangle`$ | $`Z_4`$ from site 3, none from site 5 |
| 5 | $`\lvert0\rangle`$ | Stays the same |

Only the edge $`1-2`$ links two active sites. Denote its graph state by

```math
\lvert G_{12}\rangle=CZ_{12}\lvert+\rangle_1\lvert+\rangle_2
=\frac{\lvert0\rangle_1\lvert+\rangle_2+
\lvert1\rangle_1\lvert-\rangle_2}{\sqrt2}.
```

The full branch state, written in labeled tensor order, is

```math
(Z_2\lvert G_{12}\rangle)
\otimes\lvert1\rangle_3
\otimes\lvert-\rangle_4
\otimes\lvert0\rangle_5.
```

The source can prepare both qubits of the edge, apply $`CZ_{12}`$ and
the known phase, and emit labels 1 and 2. It then prepares and emits label
4 and the two inactive singleton outputs. The order $`(1,2,4,3,5)`$
uses at most two coherent qubits at the source in this branch. No output
returns to the source. The registers at the receiver retain their labels,
so the different arrival order does not alter the intended labeled state.

The branch probability is $`t^3(1-t)^2/4`$. The other masks and inactive
bits give their own states and probabilities. Averaging all of them, not
just this branch, gives the prescribed thermal state. Some rare branches
contain larger connected components; a uniform peak memory bound needs
the fallback construction in the [thermal ensemble proof](../science/thermal-ensemble.md).
The two-qubit bound just calculated describes this particular simple
component-preparation branch, not a guarantee for every branch.

## A cut test for a separately chosen order

Now use the cut $`L=\{1,2\}`$, $`R=\{3,4,5\}`$. Edge $`2-3`$
crosses it. Measure all other sites in the $`Z`$ basis and apply the local
corrections determined by their outcomes. The two-vertex graph-state test
corresponds to the stabilizer projector

```math
B_{23}=\frac{(I+K_2)(I+K_3)}4.
```

On the unconditional thermal target at $`t=0.45`$, its probability is
$`((1+0.45)/2)^2=0.525625`$. A state with Schmidt number one
across this cut cannot pass a perfect Bell-state test on the crossing
pair with probability greater than $`1/2`$, even after local
corrections. This illustrates the direction of the converse. One edge
alone yields only a small numerical distinction and does not establish
the macroscopic memory law.

On an expander, a balanced cut contains many crossing edges, and a large
induced matching supports a simultaneous count test with a robust
exponential separation. The [scheduling converse](../science/scheduling-converse.md)
proves that statement with a general dimension-$`D`$ interface.
