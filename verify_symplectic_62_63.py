#!/usr/bin/env python3
"""
Verification harness for Cov(Z_62, Z_63) and degree-2 bridge invariance at theta_h = pi/2,
with deterministic SHA-256 verification receipt generation.
"""

import hashlib
import json
import math
from typing import Dict, Any, List


REFERENCE_TRAJECTORY: List[Dict[str, Any]] = [
    {"angle_label": "pi/8", "step": 1, "z62": 0.923880, "z63": 0.923880, "z62_z63": 0.853553},
    {"angle_label": "pi/8", "step": 2, "z62": 0.978553, "z63": 0.853553, "z62_z63": 0.853553},
    {"angle_label": "pi/8", "step": 20, "z62": 0.916639, "z63": 0.850956, "z62_z63": 0.821892},
    {"angle_label": "pi/8", "step": 60, "z62": 0.682897, "z63": 0.736330, "z62_z63": 0.732428},
    {"angle_label": "pi/4", "step": 1, "z62": 0.707107, "z63": 0.707107, "z62_z63": 0.500000},
    {"angle_label": "pi/4", "step": 2, "z62": 0.750000, "z63": 0.500000, "z62_z63": 0.500000},
    {"angle_label": "pi/4", "step": 20, "z62": 0.257958, "z63": 0.227020, "z62_z63": 0.219088},
    {"angle_label": "pi/4", "step": 60, "z62": 0.030673, "z63": 0.024456, "z62_z63": 0.053516},
    {"angle_label": "3pi/8", "step": 1, "z62": 0.382683, "z63": 0.382683, "z62_z63": 0.146447},
    {"angle_label": "3pi/8", "step": 20, "z62": 0.000000, "z63": 0.000000, "z62_z63": 0.000000},
    {"angle_label": "3pi/8", "step": 60, "z62": 0.000000, "z63": 0.000000, "z62_z63": 0.000000},
    {"angle_label": "pi/2", "step": 1, "z62": 0.000000, "z63": 0.000000, "z62_z63": 0.000000},
    {"angle_label": "pi/2", "step": 20, "z62": 0.000000, "z63": 0.000000, "z62_z63": 0.000000},
    {"angle_label": "pi/2", "step": 60, "z62": 0.000000, "z63": 0.000000, "z62_z63": 0.000000},
]


def compute_covariance(z_i: float, z_j: float, z_ij: float) -> float:
    """Computes connected two-point covariance Cov(Z_i, Z_j) = <Z_i Z_j> - <Z_i><Z_j>."""
    return z_ij - (z_i * z_j)


def verify_records(records: List[Dict[str, Any]], tol: float = 1e-6) -> Dict[str, Any]:
    """Verifies covariance consistency and degree-2 bridge invariance at theta_h = pi/2."""
    evaluated = []
    bridge_violations = []
    positive_cov_count = 0

    for row in records:
        product_term = row["z62"] * row["z63"]
        cov = compute_covariance(row["z62"], row["z63"], row["z62_z63"])

        if cov > tol:
            positive_cov_count += 1

        if row["angle_label"] == "pi/2":
            if abs(row["z62"]) > tol or abs(cov) > tol:
                bridge_violations.append({
                    "step": row["step"],
                    "z62": row["z62"],
                    "cov": cov,
                })

        evaluated.append({
            **row,
            "product_z62_z63": round(product_term, 6),
            "cov_z62_z63": round(cov, 6),
        })

    theta_pi2_val = math.pi / 2.0
    return {
        "protocol": "Protocol A Symplectic Verification",
        "degree_2_bridge_node": "Q_62",
        "neighbor_degree_3_nodes": ["Q_61", "Q_63"],
        "clifford_drive_angle_rad": round(theta_pi2_val, 9),
        "tolerance": tol,
        "total_records_checked": len(evaluated),
        "positive_covariance_records": positive_cov_count,
        "degree_2_bridge_invariant_passed": len(bridge_violations) == 0,
        "bridge_violations": bridge_violations,
        "records": evaluated,
    }


def generate_sha256_receipt(report: Dict[str, Any], output_path: str = "symplectic_verification_receipt.json") -> str:
    """Serializes canonical report and writes a SHA-256 verification receipt to disk."""
    canonical_bytes = json.dumps(report, sort_keys=True, separators=(",", ":")).encode("utf-8")
    digest = hashlib.sha256(canonical_bytes).hexdigest()

    receipt = {
        "receipt_type": "SHA256_VERIFICATION_RECEIPT",
        "sha256": digest,
        "report": report,
    }

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(receipt, f, indent=2)

    return digest


if __name__ == "__main__":
    report = verify_records(REFERENCE_TRAJECTORY)
    sha256_digest = generate_sha256_receipt(report)
    print(f"Verification passed: {report['degree_2_bridge_invariant_passed']}")
    print(f"Positive Cov(Z_62, Z_63) records: {report['positive_covariance_records']}/{report['total_records_checked']}")
    print(f"SHA-256 Receipt: {sha256_digest}")
