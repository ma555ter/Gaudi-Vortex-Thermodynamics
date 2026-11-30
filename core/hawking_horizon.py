#!/usr/bin/env python3
from decimal import Decimal, getcontext
getcontext().prec = 150

a, b = 0, 1
for _ in range(287):
    a, b = b, a + b

f_287 = Decimal(a)
s_holo = f_287 * f_287
lambda_p = Decimal(1) / s_holo
s_grid = s_holo.ln()
pi = Decimal("3.14159265358979323846264338327950288419716939937510")
t_h = (lambda_p / Decimal(3)).sqrt() / (Decimal(2) * pi)

print("=== HORIZON N=287 (12*24-1) ===")
print(f"F_287 = {f_287:.6e} | Lambda = {lambda_p:.6e}")
print(f"S_grid = {s_grid:.4f} | S_holo = {s_holo:.6e} | T_H = {t_h:.6e}")
