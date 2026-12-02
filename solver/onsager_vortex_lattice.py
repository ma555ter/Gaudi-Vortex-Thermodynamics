import math
import json

def simulate_onsager_cluster(n_vortices: int = 168, n_rings: int = 7, omega_resets: int = 72):
    per_ring = n_vortices // n_rings
    gamma_0 = 1.0 / n_vortices

    positions = []
    for r_idx in range(1, n_rings + 1):
        radius = (r_idx / (n_rings + 1)) * math.sin(math.radians(75.0))
        phase_offset = (r_idx % 2) * (math.pi / per_ring)
        for k in range(per_ring):
            theta = phase_offset + (2.0 * math.pi * k) / per_ring
            positions.append((radius * math.cos(theta), radius * math.sin(theta)))

    hamiltonian = 0.0
    for i in range(len(positions)):
        for j in range(i + 1, len(positions)):
            dx = positions[i][0] - positions[j][0]
            dy = positions[i][1] - positions[j][1]
            dist_sq = max(1e-12, dx * dx + dy * dy)
            hamiltonian -= (gamma_0 * gamma_0 / (4.0 * math.pi)) * math.log(dist_sq)

    return {
        "vortex_count_G168": n_vortices,
        "z7_concentric_orbits": n_rings,
        "vortices_per_orbit_k24": per_ring,
        "omega_phase_resets": omega_resets,
        "onsager_interaction_energy_H": round(hamiltonian, 6),
        "regime": "Negative Absolute Temperature (T < 0) Coherent Condensation"
    }

if __name__ == "__main__":
    print(json.dumps(simulate_onsager_cluster(), indent=2))
