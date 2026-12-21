# Model: preparing labeled quantum outputs one at a time

The output is a known $`N`$-qubit state, not a classical description of that state, not the result of a measurement on it, and not a stream of unknown input data. Each physical output qubit has its own vertex label. We compare three ways of choosing the order in which these labeled outputs leave a single preparation apparatus.

## Preparation contract

Let $`V`$ be an $`N`$-element label set. The apparatus:

- starts with no quantum system entangled with any future output recipient;
- may introduce fresh local product-state qubits, apply arbitrary quantum operations and use arbitrary classical computation, records, and randomness;
- emits every label in $`V`$ exactly once, with the corresponding physical qubit, and never interacts with a qubit after emitting it;
- retains at most a $`D`$-dimensional coherent register at every cut between successive emissions.

We write $`q=\log_2 D`$ for the persistent coherent memory in qubits (or use $`q`$ qubits when $`D=2^q`$). All coherent systems retained by the apparatus, including un-emitted prepared output qubits, count. Classical information is not counted as coherent memory. We distinguish the cut-based memory from **peak live qubits**, which also counts fresh working qubits during an emission. The converse bounds even the cut-based quantity; the constructions below bound peak live qubits. For exact dimension statements a sequential isometry can use one fresh output qubit in addition to the cut-based memory.

There is no uncounted quantum side channel or exterior coherent storage that can be accessed again. In particular, the model does not allow a recipient to send emitted quantum data back or perform measurements on it for the apparatus. No restriction on gate locality in the apparatus is imposed for the general lower bound. An arbitrary output label can be addressed; routing and storage *after* an output leaves the apparatus, timing constraints at recipients, physical noise and preparation of hardware are separate costs.

For a specified target $`\rho`$ on the tensor factors labeled by $`V`$, the error is the unconditional half trace distance

```math
T(\sigma,\rho)=\tfrac12\left\|\sigma-\rho\right\|_1\le\epsilon.
```

The quantum marginal $`\sigma`$ is assembled by label and averages over classical randomness, the schedule, measurements, and every fallback. The target does not impose independent release metadata. If the conditional state given the order itself were required to approximate $`\rho`$, the adaptive construction would not satisfy that different contract.

## What may determine the order?

An order $`\pi`$ is a permutation of the labels. It is classical, so each run has a definite realized $`\pi`$. We compare:

- **Fixed order:** one predetermined permutation, itself allowed to be globally optimized using the known target and graph.
- **Menu of orders:** at most $`K`$ distinct permutations occur with nonzero probability; their choice can depend on the preparation's classical records.
- **Flexible order:** no cap on the selection of permutations. The actual Shannon entropy $`H_2(\Pi)`$ of the realized order, measured in bits, is a separately visible classical resource.

The menu and flexible models allow a choice made in advance or incrementally during preparation. A coherent superposition of unlabeled emission histories is not the operational model. The constructive scheme chooses its order in advance from a classical sample.

## A cut lemma valid for every adaptive instrument

A bipartite mixed state has Schmidt number at most $`D`$ if it can be decomposed into pure states of Schmidt rank at most $`D`$. For any specified order, choose any prefix $`A`$, with complementary set $`B=V\setminus A`$. Conditional on this order, the output state has Schmidt number at most $`D`$ across $`A:B`$.

To see this, refine the initial apparatus state into pure states and every operation into Kraus trajectories, including discarded local environment outcomes. These refinements are mathematical decompositions, not extra information needed by the actual protocol. On each complete trajectory, cut the protocol just after the prefix has left. The only quantum connection from the prefix to any future emissions is the retained register, whose dimension is at most $`D`$. The rank across the prefix and register is at most $`D`$. All subsequent maps and even conditioning on later trajectory outcomes act locally on the apparatus side, and cannot increase this Schmidt rank. Tracing the residual apparatus can also be refined into local Kraus outcomes. Mixing trajectories with the same realized order preserves the bound.

In particular, a later decision about which label comes next does not evade the lemma. Grouping complete classical trajectories by their eventual order restricts their mixture; each trajectory in that group still has the same chosen label prefix. For continuous or countably many classical records, the conclusion follows by closedness of the convex hull of Schmidt-rank-bounded pure states in the finite output space.

## The exact state class for a fixed order

For completeness, the fixed-order cut-memory model has an equivalent ensemble description. For a pure state $`|\psi\rangle`$, put $`r_j(\psi,\pi)`$ equal to its Schmidt rank across the first $`j`$ labels in order $`\pi`$ and the remaining labels. Then the possible output states at persistent dimension $`D`$ are precisely

```math
\mathcal S_{\pi,D}
=\mathrm{conv}\left\{
|\psi\rangle\langle\psi|:
r_j(\psi,\pi)\le D\ \text{for every }j
\right\}.
```

The forward inclusion follows from the trajectory proof, simultaneously at every cut of a given trajectory. The reverse inclusion is constructive. First sample the pure member of the ensemble. Let $`{|R_{j,\mu}\rangle}`$ be an orthonormal Schmidt-support basis on the tail after $`j`$ emissions, of size $`r_j`$, with the two boundary ranks $`r_0=r_N=1`$. The Schmidt support at the preceding cut lies in the tensor product of the next output qubit and the next tail support; this follows by taking the tail partial trace of the positive Schmidt-weighted sum. Thus the basis vectors satisfy expansions

```math
|R_{j-1,\alpha}\rangle
=\sum_{b\in\{0,1\},\mu}
A^{[j]}_{b,\mu;\alpha}|b\rangle_{\pi(j)}
|R_{j,\mu}\rangle.
```

Orthonormality implies that $`A^{[j]}`$ is an isometry from the preceding support into one output qubit and the next support. Execute these isometries successively and release each output. Embedding each support in a $`D`$-dimensional register gives the stated cap; $`\lceil\log_2 D\rceil`$ memory qubits and one fresh output qubit suffice at a step. At the last cut the memory is independent of the pure output and may be reset. A finite ensemble suffices by finite-dimensional convexity.

For a given menu $`\mathcal P`$, taking the convex hull of the union of $`\mathcal S_{\pi,D}`$ over $`\pi\in\mathcal P`$ characterizes mixed outputs. Thus optimizing one common order for a mixed state differs from allowing each ensemble member its own order. The result below establishes a large difference on physical finite-temperature states; it does not claim that ensemble-based extensions of pure-state entanglement measures are new.

## Graph and state conventions

We use a simple known graph $`G=(V,E)`$ of maximum degree $`\Delta`$. Write $`U_G=\prod_{uv\in E}CZ_{uv}`$ and define

```math
|G\rangle=U_G|+\rangle^{\otimes N},
\qquad
K_v=X_v\prod_{w\sim v}Z_w.
```

The commuting graph Hamiltonian is $`H_G=-J\sum_v K_v`$, $`J>0`$, and the target is its Gibbs state at inverse temperature $`\beta`$. The parameter $`t=\tanh(\beta J)`$ encodes temperature. All asymptotic statements take a graph-family size to infinity at a fixed $`t`$ and fixed error unless stated otherwise.

A fixed-order cut need not be the half-output cut. We will select a cut with many crossing edges and an induced matching among them. This is a matching whose endpoints induce exactly its selected edges in the entire graph, with no extra edges between any pair of selected endpoints. Its role is explained in the [converse](scheduling-converse.md).
