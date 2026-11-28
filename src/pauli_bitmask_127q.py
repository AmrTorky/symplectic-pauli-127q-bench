#!/usr/bin/env python3
"""
127-Qubit Heavy-Hex Symplectic Pauli-Path Bitmask Solver.
Author: Amr Torky
"""

import math
import networkx as nx


def build_eagle_127_heavy_hex() -> nx.Graph:
    g = nx.Graph()
    g.add_nodes_from(range(127))
    row_nodes = [
        list(range(0, 14)),
        list(range(18, 33)),
        list(range(37, 51)),
        list(range(55, 70)),
        list(range(74, 88)),
        list(range(92, 107)),
        list(range(111, 126)),
    ]
    for r in row_nodes:
        for i in range(len(r) - 1):
            g.add_edge(r[i], r[i + 1])

    bridges = [
        ([14, 15, 16, 17], [3, 7, 11, 13], [18, 22, 26, 30]),
        ([33, 34, 35, 36], [20, 24, 28, 32], [37, 41, 45, 49]),
        ([51, 52, 53, 54], [39, 43, 47, 50], [55, 59, 63, 67]),
        ([70, 71, 72, 73], [57, 61, 65, 69], [74, 78, 82, 86]),
        ([88, 89, 90, 91], [76, 80, 84, 87], [92, 96, 100, 104]),
        ([107, 108, 109, 110], [94, 98, 102, 106], [111, 115, 119, 123]),
    ]
    for b_list, top_list, bot_list in bridges:
        for b, t, bt in zip(b_list, top_list, bot_list):
            g.add_edge(t, b)
            g.add_edge(b, bt)

    g.add_edge(125, 126)
    return g


def propagate_pauli_bitmask(
    edges: list[tuple[int, int]],
    init_terms: dict[tuple[int, int], float],
    theta_h: float,
    steps: int,
    cutoff: float = 1e-5,
    max_terms: int = 25000,
) -> float:
    """Backward Heisenberg propagation of Pauli strings represented as (z_mask, x_mask)."""
    c = math.cos(theta_h)
    s = math.sin(theta_h)
    active = dict(init_terms)

    for _ in range(steps):
        # 1. Backward R_X^\dagger(theta_h) layer across active qubits
        qubits_in_use = set()
        for zm, xm in active:
            union = zm | xm
            q = 0
            while union:
                if union & 1:
                    qubits_in_use.add(q)
                union >>= 1
                q += 1

        for q in sorted(qubits_in_use):
            bit = 1 << q
            nxt = {}
            for (zm, xm), coeff in active.items():
                zb = (zm >> q) & 1
                xb = (xm >> q) & 1
                if zb == 1 and xb == 0:
                    # Z -> cos(th) Z - sin(th) Y
                    if abs(coeff * c) >= cutoff:
                        nxt[(zm, xm)] = nxt.get((zm, xm), 0.0) + coeff * c
                    if abs(coeff * s) >= cutoff:
                        nxt[(zm, xm | bit)] = nxt.get((zm, xm | bit), 0.0) - coeff * s
                elif zb == 1 and xb == 1:
                    # Y -> cos(th) Y + sin(th) Z
                    if abs(coeff * c) >= cutoff:
                        nxt[(zm, xm)] = nxt.get((zm, xm), 0.0) + coeff * c
                    if abs(coeff * s) >= cutoff:
                        nxt[(zm, xm ^ bit)] = nxt.get((zm, xm ^ bit), 0.0) + coeff * s
                else:
                    nxt[(zm, xm)] = nxt.get((zm, xm), 0.0) + coeff
            active = {k: v for k, v in nxt.items() if abs(v) >= cutoff}

        # 2. Backward U_ZZ^\dagger(-pi/2) Clifford conjugation across all edges
        for u, v in edges:
            bu, bv = 1 << u, 1 << v
            pair_mask = bu | bv
            nxt = {}
            for (zm, xm), coeff in active.items():
                xu = (xm >> u) & 1
                xv = (xm >> v) & 1
                if xu ^ xv:
                    zu = (zm >> u) & 1
                    zv = (zm >> v) & 1
                    sign = -1.0 if ((xu & zu) ^ (xv & zv)) else 1.0
                    new_zm = zm ^ pair_mask
                    nxt[(new_zm, xm)] = nxt.get((new_zm, xm), 0.0) + sign * coeff
                else:
                    nxt[(zm, xm)] = nxt.get((zm, xm), 0.0) + coeff
            active = nxt

        if len(active) > max_terms:
            sorted_items = sorted(active.items(), key=lambda item: abs(item[1]), reverse=True)[:max_terms]
            active = dict(sorted_items)

    # Evaluate <0^N | O | 0^N>: sum coefficients where x_mask == 0
    return sum(coeff for (zm, xm), coeff in active.items() if xm == 0)
