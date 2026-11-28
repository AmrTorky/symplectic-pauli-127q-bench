import math
from src.pauli_bitmask_127q import build_eagle_127_heavy_hex, propagate_pauli_bitmask


def test_heavy_hex_topology():
    g = build_eagle_127_heavy_hex()
    assert g.number_of_nodes() == 127
    assert g.number_of_edges() == 144


def test_exact_depth2_and_depth3_covariance():
    g = build_eagle_127_heavy_hex()
    edges = list(g.edges())
    th = math.pi / 4.0

    # Depth 2 exact check: Cov(Z62, Z63) == +0.125000
    z62_d2 = propagate_pauli_bitmask(edges, {(1 << 62, 0): 1.0}, th, steps=2)
    z63_d2 = propagate_pauli_bitmask(edges, {(1 << 63, 0): 1.0}, th, steps=2)
    z62z63_d2 = propagate_pauli_bitmask(edges, {((1 << 62) | (1 << 63), 0): 1.0}, th, steps=2)
    cov_d2 = z62z63_d2 - (z62_d2 * z63_d2)
    assert abs(cov_d2 - 0.125000) < 1e-5

    # Depth 3 exact check: Cov(Z62, Z63) == +0.105469
    z62_d3 = propagate_pauli_bitmask(edges, {(1 << 62, 0): 1.0}, th, steps=3)
    z63_d3 = propagate_pauli_bitmask(edges, {(1 << 63, 0): 1.0}, th, steps=3)
    z62z63_d3 = propagate_pauli_bitmask(edges, {((1 << 62) | (1 << 63), 0): 1.0}, th, steps=3)
    cov_d3 = z62z63_d3 - (z62_d3 * z63_d3)
    assert abs(cov_d3 - 0.105469) < 1e-5
