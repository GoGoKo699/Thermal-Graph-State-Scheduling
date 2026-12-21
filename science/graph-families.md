# Graph families and temperature windows

We apply the [flexible preparation](thermal-ensemble.md) and [order-menu converse](schedule-entropy.md) to two elementary geometries. The comparison takes the number of vertices $`N`$ to infinity at a fixed temperature parameter and half-trace error $`0\lt\epsilon\lt1`$. Constants may depend on these parameters and the graph-family geometry.

## A. Three-regular expanders: extensive versus logarithmic memory

Let $`G_N`$ be a family of simple three-regular edge-expanders, with a constant $`h>0`$ satisfying

```math
e(A,V\setminus A)\ge h|A|
\qquad (0\lt |A|\le N/2).
```

Families of bounded-degree edge-expanders are standard; see the survey by [Hoory, Linial and Wigderson](https://doi.org/10.1090/S0273-0979-06-01126-8). No property other than the displayed expansion and degree bound is needed for the lower result.

Every permutation has a cut after $`\lfloor N/2\rfloor`$ emissions with at least $`h\lfloor N/2\rfloor`$ crossing edges. The induced-matching lemma yields a common matching size at least

```math
m=\left\lceil h\lfloor N/2\rfloor/24\right\rceil.
```

Thus for every fixed $`t\gt\sqrt2-1`$, arbitrary fixed-order preparation needs $`\Omega_t(N)`$ coherent qubits at fixed error. Initializing all vertices, applying the graph circuit and independent thermal $`Z`$ errors, and emitting in a predetermined order gives an $`O(N)`$ upper bound.

### Uniform component tail below one half

For $`t\lt1/2`$, breadth-first exploration of an active site component conditional on its root being active is dominated by a branching process. The root has at most three fresh neighbor trials, each active with probability $`t`$. Every later vertex has at most two fresh neighbor trials (one edge already leads to its parent). A neighbor previously seen contributes no new vertex. Unexplored site states are independent; one may pad the missing trials by independent Bernoulli variables to obtain domination by a Galton–Watson process.

For a subtree rooted at an active nonroot vertex, let $`T`$ be its total progeny in the dominating process with offspring law $`\mathrm{Binomial}(2,t)`$, including the vertex itself. To show an exponential tail, choose $`x>1`$ sufficiently close to one that $`(1-t+tx)^2\lt x`$; the derivative of the left side at one is $`2t\lt1`$. Choose $`s>1`$ close enough to one that

```math
s(1-t+tx)^2\le x.
```

The generating function of the total progeny truncated at any depth is at most $`x`$ by induction, using recursion $`F\mapsto s(1-t+tF)^2`$. Monotone convergence then gives $`\mathbb E s^T\le x`$. The root moment is bounded by $`s(1-t+tx)^3`$. Thus every site component size has a uniform bound $`A e^{-bk}`$ by Markov, with $`b=\ln s>0`$ and $`A=s(1-t+tx)^3`$. This argument holds on any graph of maximum degree three, independently of its cycle structure.

For the unmodified expander family the window

```math
\sqrt2-1\lt t\lt1/2
```

therefore gives the following separation. Best possible fixed-order memory is $`\Theta(N)`$ at fixed error. The flexible physical preparation uses $`O(\log(N/\epsilon))`$ peak live qubits and $`O(N)`$ ideal Clifford gates. Every subexponential menu of orders still requires $`\Omega(N)`$ coherent qubits. Achieving sublinear coherent memory forces $`H_2(\Pi)=\Omega(N)`$, while the algorithm attains $`H_2(\Pi)\le Nh_2(t)`$. Thus order-entropy scaling is matched on the low-coherent-memory side of this example.

This graph is a bounded-degree interaction graph but is not asserted to have a fixed-dimensional geometric layout. Locality in Euclidean space is not used for the expander result.

## B. A square lattice: geometric boundary scale versus a square-root logarithm

Let $`G`$ be the open $`L\times L`$ square grid with $`N=L^2`$. Each permutation has a prefix containing $`\lfloor N/2\rfloor`$ vertices. If at least $`L/4`$ rows contain both a prefix and a nonprefix vertex, each such row has a horizontal crossing edge. Otherwise there is both an all-prefix and an all-nonprefix row for all sufficiently large $`L`$, since each side contains about half the vertices. Every column then has a vertical crossing edge. In either case, the cut has at least $`L/4`$ crossing edges. The degree bound four gives a common induced-matching size at least of order $`L`$.

The cut converse yields $`q=\Omega_t(L)`$ for fixed order at fixed error when $`t\gt\sqrt2-1`$. For a matching deterministic upper bound, keep two adjacent rows live, apply every same-row and inter-row edge before emitting the earlier row, and continue. Applying independent thermal $`Z`$ errors before each qubit leaves gives the exact target with $`O(L)`$ peak live qubits.

For $`t\lt1/2`$, the site cluster's size is dominated by the independent bond-percolation cluster on the square grid at bond probability $`t`$, conditional on the site root being active. One coupling explores from that root and, whenever an edge queries a previously unexplored site, sets the site's Bernoulli activity to the queried independent bond's Bernoulli status. Repeated visits to already explored sites do not discover a new vertex. Every active discovered vertex is then joined to the root by an open path of queried bonds; the full open-bond cluster may be larger. The bond threshold on the infinite square lattice is $`1/2`$ ([Kesten, 1980](https://sites.math.northwestern.edu/~auffing/papers/K12.pdf)), and subcritical cluster sizes have an exponential tail ([Aizenman and Barsky, 1987](https://math.bme.hu/~balint/oktatas/perkolacio/percolation_papers/aizenman_barsky.pdf)). Finite-grid clusters are contained in the infinite-grid model, giving the needed uniform constants.

The flexible planar-component construction thus uses $`O(\sqrt{\log(N/\epsilon)})`$ peak live qubits for $`\sqrt2-1\lt t\lt1/2`$. Any subexponential menu in the cut scale $`L=\sqrt N`$ still needs $`\Omega(L)`$ qubits. Sublinear-in-$`L`$ coherent memory requires $`H_2(\Pi)=\Omega(L)`$; the general schedule-entropy upper remains $`O(N)`$ on this grid, and we do not claim these two entropy scales match.

## C. Finite subdivision: the entire witness-positive temperature range

The preceding examples use a common fixed window so that a local Bell witness and a subcritical component law coexist. There is also a bounded-degree graph construction showing this coexistence for every fixed $`\sqrt2-1\lt t\lt1`$, if the geometry can depend on temperature.

Start from either coarse family above. Replace every coarse edge by a path of $`\ell`$ edges, inserting $`\ell-1`$ vertices on it. Choose $`\ell`$, independent of family size, large enough that

```math
p=t^{\ell-1}\lt1/(\Delta-1),
```

where $`\Delta`$ is the maximum coarse degree. The coarse bond event that all intermediate vertices on an individual path are active has probability $`p`$ and is independent across paths. Ignore coarse-vertex inactivity when forming a dominating coarse bond cluster.

Every active component of the enlarged graph that contains coarse vertices projects to a subset of one such coarse bond cluster. In fact, the active coarse vertices in that component must be connected by completely active paths. The other active vertices of the component can only be along paths incident to those coarse vertices, possibly ending partway along an edge. If that component contains $`b`$ coarse vertices, its total size is at most $`[1+\Delta(\ell-1)] b`$. A component containing no coarse vertex stays on a single path and has size at most $`\ell-1`$. As for the branching argument above, subcritical bond exploration is bounded by a Galton–Watson process with at most $`\Delta-1`$ Bernoulli-$`p`$ children away from the root. The strict inequality displayed above gives a uniform exponential tail. The same hard-cutoff constructions apply.

For the lower bound, choose the prefix of any permutation just after half of the original coarse vertices have been emitted. Each coarse crossing edge has a subdivided path with endpoints on opposite sides, so the path must contain at least one actual crossing edge. Different coarse paths are edge-disjoint. The coarse expansion or grid row argument therefore still gives the original cut scale; greedy induced-matching extraction now uses the enlarged graph's bounded degree. The enlarged number of vertices is proportional to the coarse number, with a fixed $`\ell`$-dependent factor. For the coarse grid it is still of order $`L^2`$.

On subdivided expanders the fixed-order memory is $`\Theta_t(N)`$ and flexible peak memory is $`O_t(\log(N/\epsilon))`$. On subdivided square grids the graph is planar and the fixed/flexible memory orders are respectively $`\Theta_t(\sqrt N)`$ and $`O_t(\sqrt{\log(N/\epsilon)})`$. The fixed-order upper for the enlarged grid is obtained by assigning horizontal-path vertices to their coarse row and vertical-path vertices to one of the two adjacent coarse rows. Each such row layer has $`O_\ell(L)`$ vertices and every edge lies within a layer or connects neighboring layers. Keeping two layers at once suffices.

All schedules and constants in this section use fixed $`\ell`$ at fixed temperature. As $`t\to1`$, the necessary subdivision length grows and these are not uniform-in-temperature bounds.

## Scope and boundary checks

- At $`t=0`$, the target is maximally mixed and product preparation uses no persistent coherent memory (one live output qubit). A cut witness based on the Bell-success fraction is not positive there.
- At $`t=\sqrt2-1`$ the two-qubit witness reaches the separable Bell-fidelity threshold exactly. The present converse does not identify the optimal preparation memory below or at that threshold.
- At $`t=1`$ the target is pure and the active graph is always the whole graph. No thermal-component memory reduction follows. With all stabilizer signs positive, the schedule-menu target failure probabilities are zero, so this common-test approach in fact still rules out small memory on the stated graph families.
- On unmodified graphs above the subcritical window, the component argument does not establish an optimal flexible memory law. An alternative mixed-state decomposition might change the answer. In particular the results do not claim that a percolation threshold is an exact scheduling transition or that logarithmic flexible width is optimal.
- The upper bounds count coherent memory in the source apparatus, not the storage and communication used by recipients to collect, label and route the outputs. With a prescribed recipient-facing temporal order those costs may prevent use of the flexible schedule.
