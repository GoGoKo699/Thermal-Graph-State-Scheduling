# Thermal Graph-State Scheduling

**Can the order in which qubits are emitted replace coherent memory in thermal many-body state preparation?** Yes. A classical order correlated with the preparation branch can reduce required coherent memory from linear to logarithmic, even though the target is one fixed mixed state and the error is measured on the entire labeled output.

## Main results

Let $`G=(V,E)`$ be a known simple graph on $`N`$ vertices. Its graph stabilizers and thermal state are

```math
K_v=X_v\prod_{u\sim v} Z_u,\qquad
\rho_{G,t}=\frac{\exp(\beta J\sum_v K_v)}{(2\cosh(\beta J))^N},
\qquad t=\tanh(\beta J).
```

A generator emits one qubit for every labeled vertex, each only once. Released qubits are inaccessible. Coherent memory counts retained quantum workspace; classical randomness, processing and output labels are available. The schedule may be fixed for all runs or selected using the classical preparation trajectory. The target is the **unconditional labeled quantum state**, not the state conditioned on the schedule.

For fixed $`\sqrt{2}-1\lt t\lt 1/2`$ and fixed global half-trace error $`0\lt\epsilon\lt1`$:

| Graph family | Best deterministic order | Branch-dependent order (upper bound) |
| --- | --- | --- |
| Three-regular edge expanders | **$`\Theta(N)`$ coherent qubits** | $`O(\log(N/\epsilon))`$ coherent qubits |
| $`L\times L`$ square lattice, $`N=L^2`$ | **$`\Theta(\sqrt N)`$ coherent qubits** | $`O(\sqrt{\log(N/\epsilon)})`$ coherent qubits |

The flexible-order upper bounds need no postselection. Their exact minima are not asserted. For every fixed $`\sqrt2-1\lt t\lt1`$, the same two separations hold on suitably subdivided versions of the graph families; the subdivision length depends on temperature, not system size. The constants are not uniform as $`t\to1`$.

**The schedule is a resource.** On expanders, any protocol with sublinear coherent memory at fixed global error requires exponentially many possible orders and linear Shannon entropy in the actual order. The component construction attains linear order entropy while using logarithmic coherent memory.

## Run the preparation

1. Independently sample an active flag at each vertex with probability $`t`$. For an inactive vertex sample a fair bit and prepare its computational-basis state.
2. Find the connected components of the induced active graph. On each active component prepare its graph state using controlled-$`Z`$ gates; apply the known local Pauli corrections from adjacent inactive bits.
3. Emit each component's labeled qubits before starting the next. Inactive singleton outputs are emitted separately. In the planar case, a recursive separator order further limits the live qubits within each component.
4. Cap component size using its subcritical cluster-size tail. On rare oversized-mask branches, emit arbitrary labeled outputs instead. Every run emits all $`N`$ labels exactly once; unconditional error is at most the probability of this branch.

The thermal ensemble is exact before the cap. Preparation uses $`O(N)`$ ideal Clifford gates on bounded-degree graphs and ordinary classical graph processing. Receiver buffering, hardware connectivity, probabilistic emitter failures and physical runtime are not priced by the coherent-memory law.

## Why a fixed order cannot match it

At a large crossing cut of any fixed output order, local computational-basis measurements isolate an induced matching of graph edges. The resulting two-qubit thermal graph states pass their maximally entangled graph-state tests with probability

```math
f=\left(\frac{1+t}{2}\right)^2\gt\frac12.
```

A source with coherent interface dimension $`D`$ has Schmidt number at most $`D`$ across its prefix cut. A Bell-count witness distinguishes the target from any state below that budget at fixed global accuracy. The witnesses pull back to the original commuting stabilizers, so their joint test also bounds mixtures of many schedules. This is why a large classical schedule menu, rather than just an improved single ordering, is necessary.

## What the output reveals about the order

On degree-three expanders in the temperature window above, any generator with sublinear coherent memory leaves linearly many bits of information about its order in the labeled qubits. A single joint stabilizer measurement reveals that much mutual information even when the receiver never sees the timing record. [Derivation and checks](science/order-information.md)

## Read the science

| Question | Account |
| --- | --- |
| Which state, output interface and resource are optimized? | [Model and main results](science/model.md) |
| How is a thermal state generated as small random components? | [Thermal ensemble and preparation](science/thermal-ensemble.md) |
| Why does every fixed order on a wide graph require memory? | [Schmidt-number converse](science/scheduling-converse.md) |
| How much classical order randomness replaces coherent memory? | [Schedule entropy](science/schedule-entropy.md) |
| What are the expander and planar-lattice guarantees? | [Graph families](science/graph-families.md) |

Start at the [science reading guide](science/README.md). The [source comparison](references/RELATED_WORK.md) distinguishes inherited percolation and pure-graph-state generation from the separation and schedule-entropy converse.

## Learn the project

The [learning guide](learning/README.md) links the selected educational anchor, its bridge to the science, the worked example and the common **30-milestone map**. The [LLM reading guide](llms.txt) maps specific questions to the canonical proofs.

## Reproduce the checks

Follow [verification](verification/README.md) for commands and scope. Finite algebraic tests check the ensemble identity, Bell-witness pullback and representative scheduling logic; the asymptotic statements follow from the analytical proofs and cited graph and percolation results.

## Scope

The order may be correlated with the preparation branch and need not be hidden from a receiver. The accuracy claim concerns the quantum marginal on labeled outputs; it does not claim closeness conditioned on a known schedule or a reduction in receiver reordering memory. The expanders are bounded degree but not necessarily local in a fixed-dimensional geometry. The square-lattice example makes the separation for a geometrically local target Hamiltonian. All results assume ideal source operations, no quantum bypass and no reinteraction with released outputs.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
