#!/usr/bin/env python3
"""Finite-dimensional checks for the thermal graph-state generation results."""
from __future__ import annotations

import argparse
import itertools
import json
import math
from pathlib import Path

import numpy as np

TOL = 2e-12
I = np.eye(2)
X = np.array([[0.0, 1.0], [1.0, 0.0]])
Z = np.diag([1.0, -1.0])
KETS = (np.array([1.0, 0.0]), np.array([0.0, 1.0]),
        np.ones(2) / math.sqrt(2))


def kron(items):
    value = 1.0
    for item in items:
        value = np.kron(value, item)
    return value


def adjacency(n, edges):
    adj = [set() for _ in range(n)]
    for u, v in edges:
        assert 0 <= u < v < n
        adj[u].add(v)
        adj[v].add(u)
    return adj


def dense_op(n, labels):
    return kron([labels.get(v, I) for v in range(n)])


def bitstrings(n):
    return list(itertools.product((0, 1), repeat=n))


def graph_phase(n, edges):
    return np.array([(-1) ** sum(bits[u] * bits[v] for u, v in edges)
                     for bits in bitstrings(n)], dtype=float)


def graph_stabilizers(n, adj):
    return [dense_op(n, {v: X, **{u: Z for u in adj[v]}}) for v in range(n)]


def thermal_state(n, edges, t):
    phase = graph_phase(n, edges)
    rho = phase[:, None] * kron([(I + t * X) / 2] * n) * phase[None, :]
    return rho


def active_components(active, adj):
    remaining = set(active)
    components = []
    while remaining:
        frontier = [min(remaining)]
        remaining.remove(frontier[0])
        component = []
        while frontier:
            v = frontier.pop()
            component.append(v)
            for u in sorted(adj[v] & remaining):
                remaining.remove(u)
                frontier.append(u)
        components.append(tuple(sorted(component)))
    return tuple(components)


def schedule(mask, adj, cap=None):
    active = {v for v, flag in enumerate(mask) if flag}
    components = active_components(active, adj)
    largest = max((len(c) for c in components), default=0)
    if cap is not None and largest > cap:
        # Deterministic product-state fallback (not conditioning on success).
        return tuple(range(len(mask))), 1, True
    inactive = tuple(v for v, flag in enumerate(mask) if not flag)
    order = tuple(v for c in components for v in c) + inactive
    return order, max(1, largest), False


def factorized_branch(labels, adj):
    """Tensor the corrected active-component graph states and inactive kets."""
    active = {v for v, label in enumerate(labels) if label == 2}
    components = active_components(active, adj)
    factors, tensor_order = [], []
    for comp in components:
        local_index = {v: k for k, v in enumerate(comp)}
        local_edges = [(local_index[u], local_index[v])
                       for u in comp for v in adj[u] if u < v and v in local_index]
        vec = graph_phase(len(comp), local_edges) / (2.0 ** (len(comp) / 2.0))
        corrections = {local_index[u] for u in comp
                       if sum(labels[v] for v in adj[u] if v not in active) % 2}
        for k, bits in enumerate(bitstrings(len(comp))):
            vec[k] *= (-1) ** sum(bits[j] for j in corrections)
        factors.append(vec)
        tensor_order.extend(comp)
    for v in sorted(set(range(len(labels))) - active):
        factors.append(KETS[labels[v]])
        tensor_order.append(v)
    vec = kron(factors)
    axes = [tensor_order.index(v) for v in range(len(labels))]
    return vec.reshape((2,) * len(labels)).transpose(axes).reshape(-1)


def half_trace(a):
    return float(sum(abs(np.linalg.eigvalsh((a + a.conj().T) / 2))) / 2)


def check_thermal_ensemble(n, edges, t, component_cap):
    adj = adjacency(n, edges)
    phase = graph_phase(n, edges)
    rho = thermal_state(n, edges, t)
    stabs = graph_stabilizers(n, adj)
    eye = np.eye(2**n)
    gibbs = eye.copy()
    for stab in stabs:
        gibbs = gibbs @ ((eye + t * stab) / 2)
    assert np.max(abs(gibbs - rho)) < TOL

    full_mix = np.zeros_like(rho)
    cap_mix = np.zeros_like(rho)
    fallback = np.zeros(2**n)
    fallback[0] = 1.0
    tail = 0.0
    largest_factorization_error = 0.0
    for labels in itertools.product((0, 1, 2), repeat=n):
        mask = tuple(label == 2 for label in labels)
        probability = t ** sum(mask) * ((1 - t) / 2) ** (n - sum(mask))
        branch = phase * kron([KETS[label] for label in labels])
        factorized = factorized_branch(labels, adj)
        inactive_phase = (-1) ** sum(labels[u] * labels[v] for u, v in edges
                                       if labels[u] != 2 and labels[v] != 2)
        disagreement = float(np.max(abs(branch - inactive_phase * factorized)))
        largest_factorization_error = max(largest_factorization_error, disagreement)
        assert disagreement < TOL
        full_mix += probability * np.outer(branch, branch)
        order, peak, oversized = schedule(mask, adj, component_cap)
        assert sorted(order) == list(range(n))
        assert peak <= component_cap
        if oversized:
            tail += probability
            cap_mix += probability * np.outer(fallback, fallback)
        else:
            cap_mix += probability * np.outer(branch, branch)

    density_error = float(np.max(abs(full_mix - rho)))
    assert density_error < TOL
    assert abs(np.trace(rho) - 1) < TOL
    assert abs(np.trace(cap_mix) - 1) < TOL
    truncation_error = half_trace(cap_mix - rho)
    assert truncation_error <= tail + TOL

    orders = {}
    capped_orders = {}
    tail_from_masks = 0.0
    for mask in itertools.product((False, True), repeat=n):
        w = t ** sum(mask) * (1 - t) ** (n - sum(mask))
        uncapped, peak, overflow = schedule(mask, adj)
        assert not overflow
        orders[uncapped] = orders.get(uncapped, 0.0) + w
        capped, _, over = schedule(mask, adj, component_cap)
        capped_orders[capped] = capped_orders.get(capped, 0.0) + w
        tail_from_masks += w * over
    assert abs(tail - tail_from_masks) < TOL
    assert abs(sum(orders.values()) - 1) < TOL
    assert abs(sum(capped_orders.values()) - 1) < TOL
    entropy = -sum(p * math.log2(p) for p in orders.values() if p)
    capped_entropy = -sum(p * math.log2(p) for p in capped_orders.values() if p)
    mask_entropy = -n * (t * math.log2(t) + (1 - t) * math.log2(1 - t))
    assert max(entropy, capped_entropy) <= mask_entropy + TOL
    return {
        "n": n,
        "t": t,
        "component_cap": component_cap,
        "ensemble_max_entry_error": density_error,
        "component_factorization_max_amplitude_error": largest_factorization_error,
        "oversized_mask_probability": tail,
        "actual_fallback_half_trace_error": truncation_error,
        "mask_entropy_bits": mask_entropy,
        "schedule_entropy_bits": entropy,
        "capped_schedule_entropy_bits": capped_entropy,
        "uncapped_distinct_orders": len(orders),
        "capped_distinct_orders": len(capped_orders),
    }


def bell_projector(n, u, v):
    eye = np.eye(2**n)
    return ((eye + dense_op(n, {u: X, v: Z})) @
            (eye + dense_op(n, {u: Z, v: X}))) / 4


def threshold_projector(projectors, k):
    """Exact commuting-projector event that at least k tests pass."""
    eye = np.eye(projectors[0].shape[0])
    result = np.zeros_like(eye)
    for assignment in itertools.product((0, 1), repeat=len(projectors)):
        if sum(assignment) < k:
            continue
        term = eye
        for passed, b in zip(assignment, projectors):
            term = term @ (b if passed else eye - b)
        result += term
    return result


def pulled_back(n, adj, retained, event, apply_correction=True):
    deleted = sorted(set(range(n)) - set(retained))
    result = np.zeros_like(event)
    for z in itertools.product((0, 1), repeat=len(deleted)):
        # Product of measured outcome projectors, on the full labeled space.
        selector = kron([(I + (-1) ** z[deleted.index(v)] * Z) / 2
                         if v in deleted else I for v in range(n)])
        correction = dense_op(n, {
            u: Z for u in retained
            if apply_correction and sum(z[k] for k, v in enumerate(deleted)
                                        if v in adj[u]) % 2
        })
        result += selector @ correction @ event @ correction @ selector
    return result


def proposal_product(n, matching, left):
    """Across-cut product that saturates the all-pass bound for this matching."""
    plus = {u if u in left else v for u, v in matching}
    return kron([KETS[2] if v in plus else KETS[0] for v in range(n)])


def check_menu_and_bell():
    # Overlapping induced matchings on a hexagon; each spans its own labeled cut.
    n, t = 6, 0.45
    edges = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (0, 5)]
    adj = adjacency(n, edges)
    rho = thermal_state(n, edges, t)
    stabs = graph_stabilizers(n, adj)
    eye = np.eye(2**n)
    matchings = [[(0, 1), (3, 4)], [(1, 2), (4, 5)]]
    cuts = [{0, 3}, {1, 4}]
    q = []
    candidates = []
    f = ((1 + t) / 2) ** 2
    pullback_error = 0.0
    uncorrected_error = 0.0
    for matching, cut in zip(matchings, cuts):
        assert_induced_crossing(matching, cut, adj)
        retained = [u for e in matching for u in e]
        bell = [bell_projector(n, *e) for e in matching]
        b = [(eye + stabs[u]) @ (eye + stabs[v]) / 4 for u, v in matching]
        for projector, graph_projector in zip(bell, b):
            good = pulled_back(n, adj, retained, projector)
            error = float(np.max(abs(good - graph_projector)))
            pullback_error = max(pullback_error, error)
            assert error < TOL
            bad = pulled_back(n, adj, retained, projector, apply_correction=False)
            uncorrected_error = max(uncorrected_error,
                                    float(np.linalg.norm(bad - graph_projector)))
        # Verify both single-pair moments, two-pair joint moment and count law.
        for k in (1, 2):
            target = f**2 if k == 2 else 1 - (1 - f)**2
            event = threshold_projector(b, k)
            assert abs(np.trace(event @ rho) - target) < TOL
            physically_pulled = pulled_back(n, adj, retained,
                                            threshold_projector(bell, k))
            assert np.max(abs(event - physically_pulled)) < TOL

        event = threshold_projector(b, 2)
        q.append(event)
        assert np.max(abs(event @ event - event)) < TOL
        vec = proposal_product(n, matching, cut)
        candidate = np.outer(vec, vec)
        assert abs(np.trace(event @ candidate) - 1 / 4) < TOL
        candidates.append(candidate)

    # Different orders use different tests, but every corrected test is diagonal
    # in one common graph stabilizer eigenbasis.
    commutator = float(np.max(abs(q[0] @ q[1] - q[1] @ q[0])))
    assert commutator < TOL
    intersection = q[0] @ q[1]
    assert np.max(abs(intersection @ intersection - intersection)) < TOL
    target_joint = float(np.trace(intersection @ rho))
    assert abs(target_joint - ((1 + t) / 2) ** n) < TOL
    target_union_lower = 1 - 2 * (1 - f**2)
    assert target_joint >= target_union_lower - TOL

    # A two-order mixture of trajectories, each rank one across its own cut.
    weights = (0.6, 0.4)
    sigma = sum(w * state for w, state in zip(weights, candidates))
    all_menu_actual = float(np.trace(intersection @ sigma))
    all_menu_bound = 1 / 4
    subset_actual = float(np.trace(q[0] @ sigma))
    subset_bound = 1 - weights[0] + weights[0] / 4
    assert all_menu_actual <= all_menu_bound + TOL
    assert subset_actual <= subset_bound + TOL
    assert target_joint - all_menu_actual <= half_trace(rho - sigma) + TOL
    assert uncorrected_error > 0.1
    return {
        "t": t,
        "matching_size": 2,
        "corrected_pullback_max_entry_error": pullback_error,
        "uncorrected_negative_control_frobenius_difference": uncorrected_error,
        "single_pair_success_probability": f,
        "all_pairs_success_probability": f**2,
        "cross_matching_commutator_max_entry": commutator,
        "target_intersection_probability": target_joint,
        "target_intersection_union_lower_bound": target_union_lower,
        "candidate_all_menu_intersection_probability": all_menu_actual,
        "candidate_all_menu_exact_upper_bound": all_menu_bound,
        "candidate_single_menu_event_probability": subset_actual,
        "candidate_single_menu_exact_upper_bound": subset_bound,
    }


def check_rank_overlap():
    """Saturate the all-pass bound with j entangled graph-state Bell pairs."""
    m, n = 3, 6
    edges = [(2 * j, 2 * j + 1) for j in range(m)]
    bell_ket = graph_phase(2, [(0, 1)]) / 2
    product_ket = kron([KETS[2], KETS[0]])
    bells = [bell_projector(n, *e) for e in edges]
    results = []
    for j in (0, 1, 2, 3):
        state = kron([bell_ket] * j + [product_ket] * (m - j))
        axes = list(range(0, n, 2)) + list(range(1, n, 2))
        svals = np.linalg.svd(state.reshape((2,) * n).transpose(axes)
                             .reshape(2**m, 2**m), compute_uv=False)
        d = int(sum(svals > TOL))
        assert d == 2**j
        largest_excess = 0.0
        eye = np.eye(2**n)
        for mask in itertools.product((0, 1), repeat=m):
            projector = eye
            for take, b in zip(mask, bells):
                if take:
                    projector = projector @ b
            prob = float(state @ projector @ state)
            bound = min(1.0, d / 2**sum(mask))
            largest_excess = max(largest_excess, prob - bound)
            assert prob <= bound + TOL
        all_prob = float(state @ threshold_projector(bells, m) @ state)
        assert abs(all_prob - d / 2**m) < TOL
        # Expand the exponential moment using the commuting projectors.
        s = 0.7
        mgf_op = eye
        for b in bells:
            mgf_op = mgf_op @ (eye + math.expm1(s) * b)
        mgf = float(state @ mgf_op @ state)
        bound = d * ((1 + math.exp(s)) / 2)**m
        assert mgf <= bound + TOL
        results.append({"schmidt_rank": d, "all_pass": all_prob,
                        "all_pass_bound": d / 2**m, "mgf": mgf,
                        "mgf_bound": bound, "max_subset_excess": largest_excess})
    return results


def crossing_matching(edges, left, adj):
    remaining = [e for e in edges if (e[0] in left) != (e[1] in left)]
    answer = []
    while remaining:
        u, v = remaining[0]
        answer.append((u, v))
        forbidden = {u, v} | adj[u] | adj[v]
        remaining = [e for e in remaining if not (set(e) & forbidden)]
    return answer


def assert_induced_crossing(matching, left, adj):
    endpoints = [u for e in matching for u in e]
    assert len(set(endpoints)) == len(endpoints)
    for u, v in matching:
        assert (u in left) != (v in left)
        assert (adj[u] & set(endpoints)) == {v}
        assert (adj[v] & set(endpoints)) == {u}


def check_cut_matchings():
    grid_edges = [(3 * j + i, 3 * j + i + 1) for j in range(3) for i in range(2)]
    grid_edges += [(3 * j + i, 3 * (j + 1) + i)
                   for j in range(2) for i in range(3)]
    examples = [
        ("hexagon", 6, [(i, i + 1) for i in range(5)] + [(0, 5)]),
        ("K3,3", 6, [(u, v) for u in range(3) for v in range(3, 6)]),
        ("3x3 grid", 9, grid_edges),
    ]
    results = []
    for name, n, edges in examples:
        adj = adjacency(n, edges)
        delta = max(map(len, adj))
        min_cut = len(edges)
        min_matching = len(edges)
        tested = 0
        for subset in itertools.combinations(range(n), n // 2):
            left = set(subset)
            b = sum((u in left) != (v in left) for u, v in edges)
            matching = crossing_matching(edges, left, adj)
            assert_induced_crossing(matching, left, adj)
            assert 2 * delta * (delta + 1) * len(matching) >= b
            min_cut = min(min_cut, b)
            min_matching = min(min_matching, len(matching))
            tested += 1
        results.append({"graph": name, "balanced_cuts_checked": tested,
                        "minimum_crossing_edges": min_cut,
                        "minimum_greedy_induced_matching": min_matching})
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="Write check results as JSON")
    args = parser.parse_args()
    results = {
        "tolerance": TOL,
        "thermal_ensemble_and_capped_schedule": [
            check_thermal_ensemble(5, [(0, 1), (1, 2), (2, 3), (3, 4)], 0.45, 2),
            check_thermal_ensemble(6, [(i, i+1) for i in range(5)] + [(0, 5)], 0.45, 3),
        ],
        "bell_and_menu": check_menu_and_bell(),
        "schmidt_rank_all_pass": check_rank_overlap(),
        "finite_cut_matching_examples": check_cut_matchings(),
        "status": "passed",
    }
    encoded = json.dumps(results, indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(encoded, encoding="utf-8")
    print(encoded, end="")


if __name__ == "__main__":
    main()
