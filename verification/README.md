# Reproduce the finite checks

From the repository root:

```bash
python3 -m pip install -r verification/requirements.txt
OPENBLAS_NUM_THREADS=1 python3 verification/verify.py --output verification/results.json
```

The script uses NumPy only. It builds dense arrays on at most six qubits and enumerates small finite combinatorial examples; there is no large-graph simulation, random search, network access or numerical optimization. All examples are deterministic. Floating-point comparisons use an absolute tolerance of `2e-12`. The output records measured quantities rather than a single pass flag.

## What is checked

- **Thermal ensemble and generation schedule.** On a five-vertex path and a six-vertex cycle at `t = 0.45`, compare the stabilizer Gibbs product, the conjugated independent-state product and the complete three-symbol ensemble. Verify each pure branch as a tensor product of its corrected active-component graph states and inactive computational-basis states, up to the known global sign. Enumerate active masks, calculate the induced order distribution and check its entropy against the independent-mask entropy. With component caps two and three, respectively, replace every oversized branch with a fixed product-state output. Verify normalization, schedule coverage, cap accounting and that half-trace error does not exceed the oversized-mask probability.
- **Corrected Bell tests and menu intersection.** Two different induced matchings on a six-cycle use different prefix cuts. Explicitly sum the local deletion-outcome projectors and their outcome-conditioned Pauli corrections. Check that the resulting Bell-success and count-threshold projectors equal their stabilizer expressions, and that the cross-matching intersection is a commuting projector. Recover the single-test and joint-test thermal probabilities. Omitting the outcome corrections is a negative control that fails the pullback identity. A two-order product-state mixture checks the finite menu and subset probability inequalities with the exact all-pass overlap bound.
- **Schmidt-rank overlap.** On three disjoint edges, tensors of graph Bell states and separable pairs have ranks one, two, four and eight across the corresponding bipartition. Verify their all-pass overlaps, every subset-pass upper bound, and the moment-generating-function upper bound. These fixtures realize equality in the full-matching overlap bound.
- **Induced cut matchings.** Enumerate balanced cuts of a hexagon, complete bipartite graph with two sides of size three, and a three-by-three square grid. Verify that the greedy edge selection crosses the cut, has no shared or adjacent endpoints, and obeys the degree-dependent counting bound.

The checked-in `results.json` is the actual output of this script. For example, the five-vertex capped ensemble has oversized-mask probability approximately 0.1913625 and actual half-trace error approximately 0.1863816. The Bell-test pullbacks and cross-matching commutator have zero maximum entry error in the chosen fixtures.

## Limits of the checks

These are finite-dimensional identity, construction and consistency checks. They do **not** prove the asymptotic component-size tail, planar separator bound, expansion-based order lower bound, or entropy separation. In particular, the small two-order example checks the menu-projector reasoning but its thermal union-bound estimate is vacuous; it is not a finite separation claim. The general results follow from the analytical proofs under their stated assumptions.
