# From Watrous to thermal graph-state scheduling

Imagine a source that must produce many qubits, one labeled output at a
time. Once a qubit has left the source, the source cannot use it again.
The target is a prescribed correlated mixed state on the full set of labels.
Can a source that changes its emission order between random preparation
branches use much less quantum memory than one that always emits the same
labels in the same order?

The selected educational anchor is **John Watrous, *The Theory of Quantum
Information*, Cambridge University Press, 2018**. The section references point
to the author's January 2018 prepublication manuscript, not a later edition.
The [author's page](https://cs.uwaterloo.ca/~watrous/TQI/) identifies the
April 2018 publication and links a
[verified table of contents](https://cs.uwaterloo.ca/~watrous/TQI/TQI.frontmatter.pdf).
The manuscript is linked, not reproduced here.

Watrous provides the mathematical language for states, channels, measurements,
bipartite entanglement, and information measures. The project-specific
stabilizer graph Hamiltonian, site-percolation argument and scheduling
converse are developed in the scientific pages, not attributed to Watrous.

## Targeted reading from the single anchor

Consult these sections alongside the indicated milestones, rather than reading
the whole textbook before approaching the research.

| Project use | Watrous manuscript sections | What to bring into this project |
|---|---|---|
| Registers, states and mixtures (M01–M05) | [2.1.1–2.1.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf), [1.1.2–1.1.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf) | Labeled tensor factors, positive trace-one operators, spectral and tensor representations, partial trace. |
| Classical mask and graph connectivity (M06–M07) | [1.2.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf) | Independent random variables; the graph exploration, cut and connectivity arguments are supplied locally. |
| Schmidt rank and memory (M08–M09, M19) | [1.1.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf), [2.2.1–2.2.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf), [6.1.1–6.1.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.6.pdf) | Singular-value decomposition in tensor products, channel representations, separability and local operations. The mixed Schmidt-number extension is derived in the project. |
| Quantitative state error and tests (M10, M22–M26) | [3.1.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf), [2.3.1–2.3.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) | Trace-distance distinguishability and the probability of a fixed measurement event. The Bell-count test using stabilizers is supplied locally. |
| Classical relative entropy and order entropy (M11, M25, M27–M28) | [5.1.1–5.1.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.5.pdf) | Relative entropy for two Bernoulli laws; Shannon entropy of the actual schedule distribution; reduction under deterministic processing. |
| Source operations and the complete task (M12, M17–M19, M30) | [2.2.1–2.2.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf), [6.1.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.6.pdf) | Channel composition and classical conditioning. The irreversible emission constraint and branch-dependent order are specific to this project. |

## Notation and project-specific conventions

Watrous writes vectors as columns and their adjoints with a superscript
asterisk. The project uses Dirac notation in many formulas.

| Object | Project notation | Meaning |
|---|---|---|
| Tensor product of registers | $`\mathcal H_V=\bigotimes_{v\in V}\mathbb C^2`$ | One output qubit per vertex label, regardless of temporal arrival position. |
| Pure-state vector and projector | $`\lvert\psi\rangle`$, $`\lvert\psi\rangle\langle\psi\rvert`$ | A pure quantum branch, distinct from the mixed target. |
| Reduction by discarding registers | $`\mathrm{Tr}_B(\rho)`$ | The state on the retained registers. |
| Trace norm | $`\lVert X\rVert_1`$ | Sum of singular values; state error is half the trace norm of the difference. |
| Memory dimension and qubit cost | $`D`$, $`q=\log_2D`$ | The maximum dimension of the retained coherent interface at cuts between emissions, and its qubit measure; a dimension bound need not be a power of two. |
| Source order | $`\pi`$ | A permutation of the vertex labels, not a permutation of the target tensor factors. |
| Thermal parameter | $`t=\tanh(\beta J)`$ | A scalar in the graph-state Gibbs family, equal to a probability in the chosen ensemble. |
| Relative entropy and schedule entropy | $`d(a\Vert b)`$ (nats), $`H(\pi)`$ (bits) | Statistical distinguishability of Bernoulli laws and uncertainty in the actual emitted permutation. |

Watrous uses base-two logarithms for entropy. The project's Chernoff estimates
use natural logarithms, so for classical probability vectors the relative
entropy in nats is the relative entropy in bits multiplied by $`\ln 2`$.
Order entropy remains in bits. This is a convention change, not a change in
physical resources.

## From a mixed state to its preparation branches

A density operator can have many pure-state ensembles. If the source makes
a classical draw $`z`$ with probability $`p_z`$ and prepares the associated
normalized vector, the unconditional quantum target is

```math
\rho=\sum_z p_z\lvert\psi_z\rangle\langle\psi_z\rvert.
```

The classical record need not be part of the delivered state. In this project
the actual classical branch can also determine the order in which the source
emits its labeled qubits. Every branch respects the same memory bound. In the exact cut-interface
formulation, one fresh output may be used during an emission in addition to
the retained register. The construction actually bounds all peak live qubits;
the lower bound already constrains the retained register at cuts.
A small ensemble-average memory is not enough.

The project's graph-state Gibbs Hamiltonian is a sum of commuting stabilizers.
For each vertex $`v`$ let

```math
K_v=X_v\prod_{u\sim v}Z_u,\qquad U_G=\prod_{uv\in E}CZ_{uv}.
```

Conjugation by the known graph circuit maps $`X_v`$ to $`K_v`$. With
$`H_G=-J\sum_v K_v`$, the normalized Gibbs state is therefore

```math
\rho_t=U_G\left(\bigotimes_{v\in V}\frac{I+tX_v}{2}\right)U_G^\dagger.
```

The single-qubit factor can be written as a mixture of
$`\lvert+\rangle\langle+\rvert`$ with weight $`t`$ and the equally
weighted $`Z`$-eigenstates with total weight $`1-t`$. At each vertex,
draw this component independently before preparation. Call the plus-state
sites active and the chosen computational-basis sites inactive.

A controlled-Z with one inactive endpoint leaves that endpoint in its
computational-basis state. It only adds a known phase on the neighboring
active endpoint. Thus within an ensemble branch quantum correlations need
be prepared only inside the connected components of the active subgraph.
The labeled mixed state has not been replaced by a product state:
the entire sampled ensemble, including the random mask and its phases,
still reconstructs $`\rho_t`$.

For a degree-three graph, a connected active component is governed by a
subcritical exploration process when $`2t\lt 1`$: after discovering a
vertex via its parent, it has at most two untested neighbors. This gives an
exponential tail for component sizes. The
[construction](../science/thermal-ensemble.md) makes that tail quantitative
and uses an explicit fallback on rare large components. Fallback probability,
not conditional success probability, bounds the unconditional error.
See the complete [five-vertex example](WORKED_EXAMPLE.md).

## Why the source's coherent interface limits entanglement

Watrous Section 1.1.3 supplies the Schmidt decomposition. For a normalized
pure state on two sets of labels $`L,R`$,

```math
\lvert\psi\rangle=\sum_{j=1}^r s_j
\lvert a_j\rangle_L\lvert b_j\rangle_R,
\qquad \sum_j s_j^2=1.
```

The number of positive coefficients is the **Schmidt rank**. A pure state is
a product across this division exactly when that rank is one.

A mixed state's **Schmidt number** is the smallest upper bound on the Schmidt
ranks of the pure branches in any of its convex decompositions. This
definition is needed because measurements, private randomness and discarding
the retained register can give a mixed final state. It is not the rank of a
density matrix, and it is not the entanglement entropy of one chosen branch.

For a fixed order, stop the source just after emitting a prefix. The
already-emitted labels form $`L`$; the source's retained quantum information
is carried entirely by a register of dimension at most $`D`$. All future
quantum outputs are generated through this interface. A pure refinement of
the trajectory yields Schmidt rank at most $`D`$ across the prefix
division. Subsequent operations on the source side do not increase that
rank, even when conditioned on a classical measurement record.
The mixture has Schmidt number at most $`D`$ across that cut.

The reverse pure-state construction follows from successive Schmidt
supports: each isometry transforms the preceding support register into one
new labeled output and the next support register. Thus a pure state with
all prefix Schmidt ranks at most $`D`$ can be generated by retaining dimension
at most $`D`$ between emissions, using a fresh output at each step. Sampling
a pure ensemble turns this into the exact class of mixed states attainable
for a given fixed order. For a menu, take the convex hull of the union of
those fixed-order classes. This is an exact ensemble characterization, not
a bound on an arbitrary mixed-state tensor-network representation.

A branch-dependent order chooses a different set $`L`$ at this temporal
prefix. It does not violate the rank bound: it relocates the cut to suit the
branch. This distinction is central to the
[model](../science/model.md) and the
[converse](../science/scheduling-converse.md).

## Turning a dimension bound into a robust measurement test

Select a balanced cut of labels. On a bounded-degree expander many edges cross
it, so a greedy selection leaves a large induced matching across the cut.
Measuring the other vertices in the computational basis and using the known
phase corrections leaves a test on a collection of disjoint crossing graph
state pairs. These operations are local to each side of the cut, with
classical communication.

A graph state on a single edge is locally equivalent to a maximally entangled
two-qubit state. The success projector on the pair, pulled back through the
deletion and correction process, is

```math
B_e=\frac{(I+K_u)(I+K_v)}4,\qquad e=uv.
```

The project's argument avoids relying only on nonzero entanglement. A
Schmidt-number-$`D`$ state has probability at most $`D/2^k`$ of passing
all the Bell tests on any fixed set of $`k`$ pairs (and at most one).
To see the pure-state bound, use a Schmidt decomposition and
Cauchy–Schwarz against the $`2^k`$-dimensional maximally entangled vector;
then extend by convexity.

For the target state, the graph stabilizer eigenvalues are independent.
The probability of passing one edge test is

```math
f=\left(\frac{1+t}{2}\right)^2.
```

The induced matching uses disjoint endpoints, so these successes are
independent on the target. The interval
$`\sqrt{2}-1\lt t\lt 1/2`$ is significant: it gives $`f\gt 1/2`$
at the same time that active components remain subcritical on a
degree-three graph.

There is a statistical distinction between the target and the memory-bounded
source. A count threshold with fraction $`a`$ strictly between one half and
$`f`$ accepts the target with high probability. Expansion of the positive
moment-generating function of the pass count, using the subset bound above,
shows that a low-dimensional source accepts with probability no greater than
$`D\exp[-m d(a\Vert 1/2)]`$ on a matching of size $`m`$.
These statements do not assume independence of the source's successes.

Watrous Section 3.1.1 explains why state distinguishability controls
differences in measurement probabilities: if

```math
\frac12\lVert\rho-\sigma\rVert_1\le\epsilon,
```

then every effect $`0\le P\le I`$ has probability difference at most
$`\epsilon`$. Thus the count test implies a robust lower bound on memory,
not merely exact rank deficiency. The proof and the natural-log Bernoulli
relative entropy are developed in the
[scheduling converse](../science/scheduling-converse.md).

## A resource that is classical but not costless

A finite menu of possible permutations can be examined by one commuting
joint measurement event: the stabilizer count tests selected for the
different permutations all commute. This permits an actual event on the
labeled output without knowing its branch's realized schedule. A union
bound controls the target's rejection probability; conditional memory bounds
apply to the matching cut for each realized schedule.

For the actual random order $`\pi`$, Shannon entropy is

```math
H(\pi)=\sum_i p_i\log_2\frac1{p_i}.
```

A large menu can be mostly unused. To obtain an entropy bound rather than
a support-size bound, apply the joint event to the most likely orders.
When the coherent register is sublinear on an expander, an exponentially
large collection of the most likely orders can carry only a limited
probability mass. The remaining probability is spread among orders each
with exponentially small probability. This gives a linear entropy
requirement. The active-mask construction achieves an entropy upper bound
$`H(\pi)\le N h_2(t)`$, because the deterministic mask-to-order rule
does not introduce more uncertainty than its independent Bernoulli inputs.
The exact comparison and error dependence are in
[schedule entropy](../science/schedule-entropy.md).

The result is about **peak coherent source memory**, not total storage or
communication at a receiver. The output labels, schedule, classical
processing, and buffer or routing requirements must not be silently
identified with that quantum register. The model charges the order support
and entropy separately, and the labeled unconditional state is the quantum
target. A receiver restricted to a fixed arrival order, or a target that
includes a prescribed schedule record, is a different problem.

The [30 milestones](MILESTONES.md) connect these foundations to the exact
construction, converse, graph-family scaling, and interpretation. Refer to
the [scientific model](../science/model.md) and its proofs for theorem
conditions and constants.
