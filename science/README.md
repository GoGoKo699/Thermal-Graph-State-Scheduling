# Scientific account

**Can choosing the order of labeled quantum outputs from classical randomness replace an extensive coherent register?** A finite-temperature graph state gives an affirmative example. Outputs are inaccessible after emission, but the source may select the emission order from its classical ensemble sample.

For Hamiltonian $`H_G=-J\sum_v K_v`$`, put `$`t=\tanh(\beta J)`$`. On three-regular expanders, at fixed `$`\sqrt2-1\lt t\lt1/2`$`, the optimal fixed-order memory is `$`\Theta(N)`$` at constant half-trace error strictly below one. Flexible preparation uses only `$`O(\log(N/\epsilon))`$` peak live qubits and `$`O(N)`$` ideal Clifford gates. On square grids the fixed-order and flexible bounds are `$`\Theta(\sqrt N)`$` and `$`O(\sqrt{\log(N/\epsilon)})`$` respectively. Fixed-length edge subdivision extends both separations to every fixed `$`\sqrt2-1\lt t\lt1`$ on temperature-dependent graph families.

The strongest conclusion compares arbitrary order menus. Suppose every permutation has an induced crossing matching of size $`m`$` across some prefix. For `$`1/2\lt a\lt f=((1+t)/2)^2`$`, any protocol with memory dimension `$`2^q`$`, using at most `$`K`$` distinct permutations and approaching the target within half trace distance `$`\epsilon`$, obeys

```math
\epsilon+K e^{-m d(a\Vert f)}+2^q e^{-m d(a\Vert1/2)}\ge1.
```

Here $`d`$` is binary relative entropy in natural logarithms. Moreover, sublinear-in-`$`m`$` coherent memory forces actual order entropy `$`H_2(\Pi)=\Omega(m)`$` in bits. On expanders `$`m=\Omega(N)`$, and this entropy order is attained by the flexible construction. The converse permits arbitrary instruments, measurement and unlimited classical records.

| Question | Account |
| --- | --- |
| What is the preparation model and the operational meaning of width? | [Model](model.md) |
| How are physical outputs created with few simultaneous qubits? | [Thermal ensemble](thermal-ensemble.md) |
| Why must a specified order carry entanglement across a cut? | [Fixed-cut converse](scheduling-converse.md) |
| How are different order-dependent cuts compared? | [Menu and entropy theorem](schedule-entropy.md) |
| Which geometries and temperatures realize the separation? | [Graph families](graph-families.md) |

The construction inherits the thermal percolation decomposition. The contribution is the operational separation between one common order and classically selected orders for the same mixed-state target, together with the robust menu and entropy restriction via a common commuting test. Bell-success projectors from different cuts pull back to the same graph-stabilizer eigenbasis.

The flexible bounds are upper bounds, not optimality claims. Rare-event fallback is included in the unconditional trace error; without it the exact construction has the stated expected memory but not a sublinear hard cap. The target is the unconditional labeled quantum marginal, not a conditional state given the schedule or a recipient-facing fixed temporal order.

## What the output reveals about the order

On degree-three expanders in the temperature window above, any generator with sublinear coherent memory leaves linearly many bits of information about its order in the labeled qubits. A single joint stabilizer measurement reveals that much mutual information even when the receiver never sees the timing record. [Derivation and checks](order-information.md)
