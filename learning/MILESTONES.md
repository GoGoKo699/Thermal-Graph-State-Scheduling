# Project understanding map: 30 milestones

This map is defined by thermal graph-state scheduling, common to all
readers, including LLMs. Its ordering and understanding targets are not
personal assessment or coaching records.

The allocation is **12 background/preliminaries milestones** and **18
narrative/innovation milestones**. The first phase connects graph-state
thermal physics, classical randomness, bipartite entanglement, and
irreversible sequential generation. The longer innovation phase has room
for the constructive component mechanism, the independent fixed-order
converse, and the actual schedule-entropy result, followed by their
geometric and operational synthesis.

The single educational anchor is John Watrous's *The Theory of Quantum
Information* (2018). The [Watrous bridge](WATROUS_BRIDGE.md) gives the
verified source version, relevant sections, translation of notation, and
the locally supplied steps. The [worked example](WORKED_EXAMPLE.md)
illustrates one branch and one cut test; exact claims and proofs remain
in the scientific account.

## Route through the project

| Phase | Milestones | Connection established |
|---|---|---|
| Background/preliminaries | [M01](#m01-labeled-registers-and-quantum-states)–[M05](#m05-mixed-states-and-preparation-ensembles) | Quantum registers, graph states, stabilizers, Gibbs states and ensembles |
| Background/preliminaries | [M06](#m06-site-masks-and-graph-components)–[M09](#m09-instruments-classical-conditioning-and-local-operations) | Local graph geometry, bipartite rank and instruments |
| Background/preliminaries | [M10](#m10-trace-distance-and-bounded-measurement-effects)–[M12](#m12-the-complete-sequential-source-task) | Distinguishability, entropy and the complete preparation model |
| Narrative/innovation | [M13](#m13-factorizing-the-thermal-density)–[M18](#m18-hard-memory-cap-without-postselection) | Thermal ensemble, subcritical components and hard peak construction |
| Narrative/innovation | [M19](#m19-the-fixed-prefix-schmidt-number-constraint)–[M26](#m26-linear-fixed-order-memory-versus-logarithmic-flexible-memory) | Operational cut converse, Bell-count witness and scaling separation |
| Narrative/innovation | [M27](#m27-a-finite-menu-of-possible-orders)–[M28](#m28-actual-schedule-entropy) | Restrictions on menus and actual classical schedule entropy |
| Narrative/innovation | [M29](#m29-planarity-separators-and-graph-family-dependence)–[M30](#m30-the-complete-scientific-story-and-its-boundaries) | Geometry-dependent consequences and scientific synthesis |

## Phase I: background/preliminaries

### M01 Labeled registers and quantum states

**Central question.** What is it that the source must deliver?

**Understanding target.** Describe a labeled tensor product of N qubit registers using a positive trace-one density operator. A vertex label identifies a physical output register, not its time of appearance.

**Prerequisites.** None within this map.

**Conceptual connection.** Distinguish the state on the ordered set of labels from the temporal ordering of its emission. The same labeled state can arrive in several orders.

**Canonical sources.** [Model](../science/model.md); [anchor bridge](WATROUS_BRIDGE.md) (2.1.1–2.1.3).

### M02 Graph states and controlled-Z gates

**Central question.** How can a graph encode a preparation circuit?

**Understanding target.** Associate a qubit to each vertex and a controlled-Z gate to each edge. Explain why applying these commuting gates to all plus states creates a graph state.

**Prerequisites.** [M01](#m01-labeled-registers-and-quantum-states)

**Conceptual connection.** The graph is a description of quantum correlations and their known preparation gates, not a promise that the source has a physical wire on each edge.

**Canonical sources.** [Thermal ensemble](../science/thermal-ensemble.md); [anchor bridge](WATROUS_BRIDGE.md) (1.1.2, 2.2.1).

### M03 Commuting stabilizers

**Central question.** What structure does each graph vertex impose?

**Understanding target.** Identify a vertex Pauli X multiplied by Z on each neighbor as its graph stabilizer. Understand its conjugation from an independent Pauli X and why graph stabilizers commute.

**Prerequisites.** [M02](#m02-graph-states-and-controlled-z-gates)

**Conceptual connection.** Independent signs in the product X basis become the joint eigenvalue labels of the graph stabilizers after the known graph circuit.

**Canonical sources.** [Thermal ensemble](../science/thermal-ensemble.md); [anchor bridge](WATROUS_BRIDGE.md) (1.1.2–1.1.3).

### M04 Gibbs weights and local polarization

**Central question.** What does the temperature parameter mean for this Hamiltonian?

**Understanding target.** Relate the Gibbs density to Boltzmann weights for commuting stabilizers and interpret the temperature-dependent coefficient t as the bias of the corresponding binary X eigenvalue.

**Prerequisites.** [M03](#m03-commuting-stabilizers)

**Conceptual connection.** Higher t means each stabilizer sign is likelier to be positive. This is not the same as a pure graph state at every finite temperature.

**Canonical sources.** [Thermal ensemble](../science/thermal-ensemble.md); [anchor bridge](WATROUS_BRIDGE.md) (1.1.3, 2.1.2).

### M05 Mixed states and preparation ensembles

**Central question.** Can one mixed state be prepared in more than one way?

**Understanding target.** Interpret a convex decomposition into pure states as sampling a classical variable and preparing the branch state, with the branch variable omitted from the final quantum marginal. Distinguish this ensemble from eigenvalue decomposition.

**Prerequisites.** [M01](#m01-labeled-registers-and-quantum-states), [M04](#m04-gibbs-weights-and-local-polarization)

**Conceptual connection.** A chosen ensemble can expose structure invisible in the density operator's eigenbasis, providing a preparation resource without changing the target.

**Canonical sources.** [Thermal ensemble](../science/thermal-ensemble.md); [anchor bridge](WATROUS_BRIDGE.md) (1.2.1, 2.1.2–2.1.3).

### M06 Site masks and graph components

**Central question.** What happens to connectivity when some vertices are independently inactive?

**Understanding target.** Describe an induced subgraph and connected components after removing inactive vertices. Explain how an independent Bernoulli active mask determines the resulting random graph.

**Prerequisites.** [M02](#m02-graph-states-and-controlled-z-gates), [M05](#m05-mixed-states-and-preparation-ensembles)

**Conceptual connection.** A graph that is large and connected need not have large active components in every temperature-dependent preparation branch.

**Canonical sources.** [Thermal ensemble](../science/thermal-ensemble.md); [anchor bridge](WATROUS_BRIDGE.md) (1.2.2).

### M07 Cuts, expansion and induced matchings

**Central question.** How does an ordering expose a graph's global geometry?

**Understanding target.** Define a cut from an emitted prefix and its complement, the crossing-edge count, a balanced cut, and a matching whose selected endpoints have no additional edges among them.

**Prerequisites.** [M02](#m02-graph-states-and-controlled-z-gates), [M06](#m06-site-masks-and-graph-components)

**Conceptual connection.** A bounded-degree graph can have a very large boundary on every balanced cut, even though each vertex has few neighbors.

**Canonical sources.** [Graph families](../science/graph-families.md); [anchor bridge](WATROUS_BRIDGE.md) (local graph definitions).

### M08 Schmidt rank and Schmidt number

**Central question.** How many coherent degrees of freedom can a bipartite state require?

**Understanding target.** Use Schmidt decomposition to interpret the number of nonzero Schmidt coefficients of a pure state. Define the mixed-state Schmidt number through the smallest maximum pure-branch rank over decompositions.

**Prerequisites.** [M01](#m01-labeled-registers-and-quantum-states), [M05](#m05-mixed-states-and-preparation-ensembles), [M07](#m07-cuts-expansion-and-induced-matchings)

**Conceptual connection.** A mixed state can have high matrix rank but small Schmidt number; memory converses concern the latter and a specified division of labels.

**Canonical sources.** [Scheduling converse](../science/scheduling-converse.md); [anchor bridge](WATROUS_BRIDGE.md) (1.1.3, 6.1.1).

### M09 Instruments, classical conditioning and local operations

**Central question.** What can a measurement record do that a coherent register cannot?

**Understanding target.** Understand a quantum instrument as operations indexed by classical outcomes; distinguish ignoring a label, keeping it for classical control, and keeping a quantum register. Understand local operations across a cut and their effect on pure-branch Schmidt rank.

**Prerequisites.** [M01](#m01-labeled-registers-and-quantum-states), [M05](#m05-mixed-states-and-preparation-ensembles), [M08](#m08-schmidt-rank-and-schmidt-number)

**Conceptual connection.** Refining a process into pure trajectories supports a rank bound even with feedback; classical information may coordinate operations without carrying quantum entanglement.

**Canonical sources.** [Model](../science/model.md); [Scheduling converse](../science/scheduling-converse.md); [anchor bridge](WATROUS_BRIDGE.md) (2.2.1–2.2.2, 2.3.1–2.3.2, 6.1.2).

### M10 Trace distance and bounded measurement effects

**Central question.** How can a single test certify preparation error?

**Understanding target.** Interpret half the trace norm of the state difference as the project's global approximation measure and explain why every fixed measurement-effect probability differs by no more than that distance.

**Prerequisites.** [M01](#m01-labeled-registers-and-quantum-states), [M09](#m09-instruments-classical-conditioning-and-local-operations)

**Conceptual connection.** To lower-bound memory robustly, seek an event with substantially different probabilities for the target and every low-memory candidate, rather than relying only on an exact rank criterion.

**Canonical sources.** [Scheduling converse](../science/scheduling-converse.md); [anchor bridge](WATROUS_BRIDGE.md) (3.1.1, 2.3.1).

### M11 Bernoulli tails and classical entropy

**Central question.** How can small individual statistical biases amplify, and how is order uncertainty measured?

**Understanding target.** Explain the Chernoff method from a positive exponential moment, binary relative entropy as its rate function, and Shannon entropy as the expected negative log probability of a classical variable.

**Prerequisites.** [M05](#m05-mixed-states-and-preparation-ensembles), [M06](#m06-site-masks-and-graph-components), [M10](#m10-trace-distance-and-bounded-measurement-effects)

**Conceptual connection.** Distinguish the count of available orders from the distribution of actual orders. Distinguish a tail estimate in nats from order entropy in bits.

**Canonical sources.** [Schedule entropy](../science/schedule-entropy.md); [Scheduling converse](../science/scheduling-converse.md); [anchor bridge](WATROUS_BRIDGE.md) (1.2.2, 5.1.1–5.1.2).

### M12 The complete sequential-source task

**Central question.** Which capabilities and costs are fixed in both models?

**Understanding target.** Combine fresh labeled outputs, irreversible emission, a hard retained coherent-memory cap at every inter-emission cut, together with a separately bounded peak live register in the construction, source-local operations, and global unconditional half-trace-distance accuracy. Contrast a fixed label order with an order selected using classical information.

**Prerequisites.** [M01](#m01-labeled-registers-and-quantum-states), [M07](#m07-cuts-expansion-and-induced-matchings), [M08](#m08-schmidt-rank-and-schmidt-number), [M09](#m09-instruments-classical-conditioning-and-local-operations), [M10](#m10-trace-distance-and-bounded-measurement-effects), [M11](#m11-bernoulli-tails-and-classical-entropy)

**Conceptual connection.** Identify why unlimited classical computation and known labels do not supply a quantum bypass, and why receiver buffering is not included in this particular source-memory comparison.

**Canonical sources.** [Model](../science/model.md); [anchor bridge](WATROUS_BRIDGE.md) (2.2.1–2.2.3).

## Phase II: narrative/innovation

### M13 Factorizing the thermal density

**Central question.** How is the many-body Gibbs state reduced to independent single-site factors?

**Understanding target.** Conjugate the sum of graph stabilizers to independent Pauli X terms, exponentiate the commuting Hamiltonian, normalize the product, and identify the local factor (I+tX)/2.

**Prerequisites.** [M03](#m03-commuting-stabilizers), [M04](#m04-gibbs-weights-and-local-polarization), [M05](#m05-mixed-states-and-preparation-ensembles), [M12](#m12-the-complete-sequential-source-task)

**Conceptual connection.** The graph entangling circuit is known and fixed; the mixedness before that circuit is local. This is the starting point for an exact ensemble identity.

**Canonical sources.** [Thermal ensemble](../science/thermal-ensemble.md); [anchor bridge](WATROUS_BRIDGE.md) (2.1.2; local Gibbs derivation).

### M14 The dilute active-mask ensemble

**Central question.** Why does a thermal factor admit a particularly useful classical decomposition?

**Understanding target.** Rewrite the single-qubit factor as a plus-state branch of probability t and two computational-basis branches of probability (1−t)/2 each. Draw this three-way choice independently on every vertex.

**Prerequisites.** [M05](#m05-mixed-states-and-preparation-ensembles), [M06](#m06-site-masks-and-graph-components), [M13](#m13-factorizing-the-thermal-density)

**Conceptual connection.** The active mask is a specific constructive ensemble choice; it is not a measurement of the already prepared target or an arbitrary assumption about its state.

**Canonical sources.** [Thermal ensemble](../science/thermal-ensemble.md); [anchor bridge](WATROUS_BRIDGE.md) (2.1.2; local ensemble derivation).

### M15 Component factorization and known phase corrections

**Central question.** What remains of an edge when one endpoint is inactive?

**Understanding target.** Track controlled-Z on inactive–active and inactive–inactive pairs, and identify the local known Z corrections on active neighbors. Conclude that each branch is a tensor product over active connected components and inactive singleton basis states.

**Prerequisites.** [M02](#m02-graph-states-and-controlled-z-gates), [M06](#m06-site-masks-and-graph-components), [M14](#m14-the-dilute-active-mask-ensemble)

**Conceptual connection.** A random classical mask breaks up the quantum preparation work without breaking the unconditional target identity. Verify this with the five-vertex worked example.

**Canonical sources.** [Thermal ensemble](../science/thermal-ensemble.md); [Worked example](WORKED_EXAMPLE.md); [anchor bridge](WATROUS_BRIDGE.md) (1.1.2; local graph-state derivation).

### M16 Subcritical component-size tails

**Central question.** Why are large components sufficiently rare on degree-three graphs?

**Understanding target.** Compare exploration from one active root with a branching process: at most three new neighbors initially and at most two thereafter. Explain why mean offspring 2t below one yields an exponential size tail, and why a union bound pays for all N possible roots.

**Prerequisites.** [M06](#m06-site-masks-and-graph-components), [M11](#m11-bernoulli-tails-and-classical-entropy), [M14](#m14-the-dilute-active-mask-ensemble), [M15](#m15-component-factorization-and-known-phase-corrections)

**Conceptual connection.** This converts temperature and maximum graph degree into a uniform probability of oversized branches, not a claim that every branch is small.

**Canonical sources.** [Thermal ensemble](../science/thermal-ensemble.md); [anchor bridge](WATROUS_BRIDGE.md) (local branching-process proof).

### M17 Component-wise emission construction

**Central question.** How does the active mask give a low-memory source?

**Understanding target.** Choose the component order from the sampled mask, prepare one graph-state component with its known phases, emit its labeled qubits, then prepare the next component or singleton. Account for peak retained systems and the number of entangling gates.

**Prerequisites.** [M12](#m12-the-complete-sequential-source-task), [M15](#m15-component-factorization-and-known-phase-corrections), [M16](#m16-subcritical-component-size-tails)

**Conceptual connection.** Keeping only one active component coherent at a time saves quantum storage because completed components need no future quantum interactions.

**Canonical sources.** [Thermal ensemble](../science/thermal-ensemble.md); [anchor bridge](WATROUS_BRIDGE.md) (2.2.1–2.2.3).

### M18 Hard memory cap without postselection

**Central question.** How can rare large branches be handled without changing the task?

**Understanding target.** Select a deterministic component-size cap from the tail bound and use a valid bounded-memory fallback on every oversized branch. Bound global half-trace error by the probability of that event; do not silently reject runs.

**Prerequisites.** [M10](#m10-trace-distance-and-bounded-measurement-effects), [M11](#m11-bernoulli-tails-and-classical-entropy), [M16](#m16-subcritical-component-size-tails), [M17](#m17-component-wise-emission-construction)

**Conceptual connection.** The source emits all N labels every time; approximation permits modifying infrequent branches, but an average memory cost or heralded success probability would be a different guarantee.

**Canonical sources.** [Thermal ensemble](../science/thermal-ensemble.md); [anchor bridge](WATROUS_BRIDGE.md) (3.1.1; local construction).

### M19 The fixed-prefix Schmidt-number constraint

**Central question.** Why must a small coherent interface constrain every fixed-order preparation?

**Understanding target.** Refine a sequential generation into pure conditional trajectories. At a prefix, the later outputs are generated through memory of dimension at most D; Schmidt rank across that emitted-prefix cut is at most D and convex mixtures inherit its Schmidt-number bound.

**Prerequisites.** [M08](#m08-schmidt-rank-and-schmidt-number), [M09](#m09-instruments-classical-conditioning-and-local-operations), [M12](#m12-the-complete-sequential-source-task), [M17](#m17-component-wise-emission-construction)

**Conceptual connection.** This is an operational dimension converse independent of circuit design. A conditional complete order fixes the cut even for an online schedule generated by classical outcomes. Conversely, successive Schmidt-support isometries prepare each rank-bounded pure branch, giving an exact ensemble characterization for a fixed order or menu.

**Canonical sources.** [Scheduling converse](../science/scheduling-converse.md); [anchor bridge](WATROUS_BRIDGE.md) (1.1.3, 2.2.2, 6.1.2).

### M20 Balanced prefix cuts on expanders

**Central question.** Why can no fixed ordering avoid a large boundary?

**Understanding target.** Take the prefix containing half the labels. On the specified bounded-degree expander family, its edge boundary has size proportional to N, independent of the particular ordering.

**Prerequisites.** [M07](#m07-cuts-expansion-and-induced-matchings), [M12](#m12-the-complete-sequential-source-task), [M19](#m19-the-fixed-prefix-schmidt-number-constraint)

**Conceptual connection.** The graph's connectivity converts an arbitrary fixed temporal ordering into a universally difficult bipartition; no graph layout algorithm avoids that boundary.

**Canonical sources.** [Graph families](../science/graph-families.md); [Scheduling converse](../science/scheduling-converse.md); [anchor bridge](WATROUS_BRIDGE.md) (local graph expansion argument).

### M21 A large induced crossing matching

**Central question.** How are many crossing edges converted into isolated test pairs?

**Understanding target.** Apply a bounded-degree greedy selection, deleting crossing edges incident to the closed neighborhoods of selected endpoints. Each choice removes only a constant number of candidates and leaves an induced matching of size proportional to the cut boundary.

**Prerequisites.** [M07](#m07-cuts-expansion-and-induced-matchings), [M20](#m20-balanced-prefix-cuts-on-expanders)

**Conceptual connection.** A raw edge count is not yet a supply of isolated Bell tests. The induced property makes the local deletion and correction construction possible.

**Canonical sources.** [Scheduling converse](../science/scheduling-converse.md); [anchor bridge](WATROUS_BRIDGE.md) (local matching argument).

### M22 Deleting other vertices and testing Bell pairs

**Central question.** How can the selected pairs be tested without a quantum operation across the cut?

**Understanding target.** Measure all other vertices in the Z basis, communicate the classical outcomes, and correct the known local phases on matched endpoints. Interpret the surviving edge graph state as a maximally entangled two-qubit state up to a local basis change.

**Prerequisites.** [M02](#m02-graph-states-and-controlled-z-gates), [M03](#m03-commuting-stabilizers), [M09](#m09-instruments-classical-conditioning-and-local-operations), [M15](#m15-component-factorization-and-known-phase-corrections), [M21](#m21-a-large-induced-crossing-matching)

**Conceptual connection.** These are local operations relative to the chosen cut and cannot raise the conditional Schmidt number beyond its memory-imposed cap. The Bell-test readout is a proof witness, not a required preparation operation.

**Canonical sources.** [Scheduling converse](../science/scheduling-converse.md); [Worked example](WORKED_EXAMPLE.md); [anchor bridge](WATROUS_BRIDGE.md) (2.3.1–2.3.2, 6.1.2).

### M23 All-pass probability and memory dimension

**Central question.** What limits a low-Schmidt-number source on a specified set of crossing Bell tests?

**Understanding target.** Use the maximal entangled overlap bound for a pure vector of limited Schmidt rank and extend it by convexity. Passing k chosen pair tests has probability at most min(1,D/2^k).

**Prerequisites.** [M08](#m08-schmidt-rank-and-schmidt-number), [M19](#m19-the-fixed-prefix-schmidt-number-constraint), [M22](#m22-deleting-other-vertices-and-testing-bell-pairs)

**Conceptual connection.** A collection of simultaneous successes probes a higher-dimensional maximally entangled vector; a bound on each pair individually would not give the needed collective converse.

**Canonical sources.** [Scheduling converse](../science/scheduling-converse.md); [anchor bridge](WATROUS_BRIDGE.md) (1.1.3, 6.1.1).

### M24 Thermal success probabilities and stabilizer projectors

**Central question.** Why is a passing Bell event simple in the original graph basis?

**Understanding target.** Identify the pullback of one corrected Bell-pair test as the product of the two positive stabilizer-sign projectors. Observe that selected matching endpoints are disjoint, so the target's pass count is a sum of independent Bernoulli variables of mean f=((1+t)/2)^2.

**Prerequisites.** [M03](#m03-commuting-stabilizers), [M04](#m04-gibbs-weights-and-local-polarization), [M13](#m13-factorizing-the-thermal-density), [M21](#m21-a-large-induced-crossing-matching), [M22](#m22-deleting-other-vertices-and-testing-bell-pairs)

**Conceptual connection.** Different selected matchings still produce commuting effects, since every pullback is a function of the same stabilizers. This will later permit a simultaneous event across distinct orderings.

**Canonical sources.** [Scheduling converse](../science/scheduling-converse.md); [anchor bridge](WATROUS_BRIDGE.md) (2.3.1; local stabilizer calculation).

### M25 A robust count-test separation

**Central question.** How do all-pass inequalities constrain the full pass count even when source outcomes are correlated?

**Understanding target.** Expand the count's positive exponential moment as a sum over subsets, insert the all-pass bound, and compare to a fair Bernoulli moment. Choose a threshold between 1/2 and f and apply Chernoff bounds to the target and candidate separately.

**Prerequisites.** [M10](#m10-trace-distance-and-bounded-measurement-effects), [M11](#m11-bernoulli-tails-and-classical-entropy), [M23](#m23-all-pass-probability-and-memory-dimension), [M24](#m24-thermal-success-probabilities-and-stabilizer-projectors)

**Conceptual connection.** The source's successes need not be independent. The exponential test bound is a consequence of its memory dimension, while target independence comes from thermal stabilizer signs.

**Canonical sources.** [Scheduling converse](../science/scheduling-converse.md); [anchor bridge](WATROUS_BRIDGE.md) (1.2.2, 3.1.1, 5.1.1–5.1.2).

### M26 Linear fixed-order memory versus logarithmic flexible memory

**Central question.** How do the upper and lower bounds meet at the same temperature?

**Understanding target.** Combine subcriticality 2t below one with the Bell-test bias f above one half. Apply the exponential count-test separation to the balanced matching and use half-trace accuracy to derive a linear coherent qubit lower bound on expanders, while the component protocol uses a logarithmic cap.

**Prerequisites.** [M16](#m16-subcritical-component-size-tails), [M18](#m18-hard-memory-cap-without-postselection), [M20](#m20-balanced-prefix-cuts-on-expanders), [M21](#m21-a-large-induced-crossing-matching), [M25](#m25-a-robust-count-test-separation)

**Conceptual connection.** The strict common interval from sqrt(2)−1 to 1/2 supplies both mechanisms. A temperature outside the interval is not covered by this proof of a separation.

**Canonical sources.** [Model](../science/model.md); [Thermal ensemble](../science/thermal-ensemble.md); [Scheduling converse](../science/scheduling-converse.md); [Graph families](../science/graph-families.md); [anchor bridge](WATROUS_BRIDGE.md) (local synthesis).

### M27 A finite menu of possible orders

**Central question.** Why does a small menu not circumvent the expander lower bound?

**Understanding target.** Select the matching count event for each order and intersect the commuting events. Bound the target's joint rejection by the sum of individual rejection probabilities. Condition candidate trajectories on their realized order and apply its corresponding test.

**Prerequisites.** [M19](#m19-the-fixed-prefix-schmidt-number-constraint), [M21](#m21-a-large-induced-crossing-matching), [M24](#m24-thermal-success-probabilities-and-stabilizer-projectors), [M25](#m25-a-robust-count-test-separation), [M26](#m26-linear-fixed-order-memory-versus-logarithmic-flexible-memory)

**Conceptual connection.** This uses one physical measurement event on the labeled state, not a test that must know private branch information. A subexponential order menu still leaves a linear peak-memory requirement.

**Canonical sources.** [Schedule entropy](../science/schedule-entropy.md); [anchor bridge](WATROUS_BRIDGE.md) (2.3.1, 3.1.1; local joint-event proof).

### M28 Actual schedule entropy

**Central question.** Why is the number of allowed orders an incomplete measure of classical scheduling?

**Understanding target.** Apply the joint-event bound to an exponentially large collection of the most likely orders. Infer that no such collection can carry almost all probability if peak coherent memory is sublinear and fixed error is less than one. Use small individual probabilities outside it to lower-bound Shannon entropy.

**Prerequisites.** [M11](#m11-bernoulli-tails-and-classical-entropy), [M18](#m18-hard-memory-cap-without-postselection), [M26](#m26-linear-fixed-order-memory-versus-logarithmic-flexible-memory), [M27](#m27-a-finite-menu-of-possible-orders)

**Conceptual connection.** In the constructive protocol, order is a deterministic function of the active mask, so its entropy is at most the mask's linear entropy. Actual entropy, rather than just the menu size, is the matched classical resource.

**Canonical sources.** [Schedule entropy](../science/schedule-entropy.md); [anchor bridge](WATROUS_BRIDGE.md) (5.1.1–5.1.2).

### M29 Planarity, separators and graph-family dependence

**Central question.** Which parts of the story change for spatially local planar arrays?

**Understanding target.** Replace expander-scale boundaries by planar cut and separator estimates. Connect a row or separator order to the square-root fixed-order memory scale and a separator recursion inside a logarithmically capped active component to the square-root-logarithmic flexible peak memory scale.

**Prerequisites.** [M07](#m07-cuts-expansion-and-induced-matchings), [M16](#m16-subcritical-component-size-tails), [M18](#m18-hard-memory-cap-without-postselection), [M19](#m19-the-fixed-prefix-schmidt-number-constraint), [M21](#m21-a-large-induced-crossing-matching), [M25](#m25-a-robust-count-test-separation), [M26](#m26-linear-fixed-order-memory-versus-logarithmic-flexible-memory)

**Conceptual connection.** Graph family controls the scale of the forced cut and the within-component frontier. A planar result needs a suitable subcritical percolation regime and the separator bound; the degree-three statement cannot simply be reused on a higher-degree grid. Explain also why subdividing edges by a fixed number of intermediate sites can enforce subcriticality at any fixed witness-positive finite temperature without removing the coarse crossing-cut scale.

**Canonical sources.** [Graph families](../science/graph-families.md); [anchor bridge](WATROUS_BRIDGE.md) (local geometric and percolation proof).

### M30 The complete scientific story and its boundaries

**Central question.** What exactly has classical scheduling changed, and what has not been established?

**Understanding target.** Connect mixed-state ensemble choice, irreversible sequential generation, the robust Schmidt-number witness, graph cut geometry and the entropy cost of emitted permutations. Explain the separation for the specified graph families and temperature regime under a hard peak memory and unconditional accuracy criterion.

**Prerequisites.** [M12](#m12-the-complete-sequential-source-task), [M18](#m18-hard-memory-cap-without-postselection), [M19](#m19-the-fixed-prefix-schmidt-number-constraint), [M26](#m26-linear-fixed-order-memory-versus-logarithmic-flexible-memory), [M27](#m27-a-finite-menu-of-possible-orders), [M28](#m28-actual-schedule-entropy), [M29](#m29-planarity-separators-and-graph-family-dependence)

**Conceptual connection.** The same labeled mixed target admits low-memory preparation with branch-dependent order, while a fixed order or restricted schedule entropy is obstructed. Receiver buffering, fixed routing, total classical processing, and a target correlated with a prescribed schedule record are different resource questions.

**Canonical sources.** [Model](../science/model.md); [Thermal ensemble](../science/thermal-ensemble.md); [Scheduling converse](../science/scheduling-converse.md); [Schedule entropy](../science/schedule-entropy.md); [Graph families](../science/graph-families.md); [anchor bridge](WATROUS_BRIDGE.md) (anchor bridge plus all scientific results).

**Further synthesis.** Why can a high-entropy schedule still reveal nothing in principle? Use the simultaneous stabilizer readout to separate that possibility from the actual low-memory expander regime. Contrast excluding most prior mass with identifying a unique schedule. [Derivation](../science/order-information.md)
