import math
import json

Z7_ORBIT = 7
K21_CORE = 21
K24_PERIPHERY = 24
G168_VORTICES = 168
M504_CYCLE = 504
SWIRL_ANGLE_DEG = 12.0

def simulate_vortex_tube(p_in_bar: float = 4.0, t_in_k: float = 293.15):
    gamma = 1.4
    cp = 1005.0
    r_air = 287.05
    p_out_bar = 1.0
    cold_fraction = K21_CORE / (K21_CORE + K24_PERIPHERY)

    dt_isen = t_in_k * (1.0 - (p_out_bar / p_in_bar) ** ((gamma - 1.0) / gamma))
    swirl_factor = math.cos(math.radians(SWIRL_ANGLE_DEG)) * (K24_PERIPHERY / (K24_PERIPHERY + 1))
    eta_vortex = 0.58 * swirl_factor

    dt_cold = dt_isen * eta_vortex
    dt_hot = dt_cold * (cold_fraction / (1.0 - cold_fraction))

    t_cold_k = t_in_k - dt_cold
    t_hot_k = t_in_k + dt_hot

    ds_cold = cp * math.log(t_cold_k / t_in_k) - r_air * math.log(p_out_bar / p_in_bar)
    ds_hot = cp * math.log(t_hot_k / t_in_k) - r_air * math.log(p_out_bar / p_in_bar)
    net_entropy = cold_fraction * ds_cold + (1.0 - cold_fraction) * ds_hot

    return {
        "invariants": {"Z7": Z7_ORBIT, "k21_cold": K21_CORE, "k24_hot": K24_PERIPHERY, "G168": G168_VORTICES, "M504": M504_CYCLE},
        "input": {"P_in_bar": p_in_bar, "T_in_C": round(t_in_k - 273.15, 2)},
        "cold_core": {"mass_fraction": round(cold_fraction, 4), "T_out_C": round(t_cold_k - 273.15, 2), "dT_K": round(-dt_cold, 2)},
        "hot_shell": {"mass_fraction": round(1.0 - cold_fraction, 4), "T_out_C": round(t_hot_k - 273.15, 2), "dT_K": round(dt_hot, 2)},
        "entropy_generation_J_kgK": round(net_entropy, 3)
    }

if __name__ == "__main__":
    print(json.dumps(simulate_vortex_tube(), indent=2))
