import math
import os

os.makedirs("viz", exist_ok=True)

def build_svg():
    w, h = 900, 420
    cx, cy = 220, 215
    svg = [
        f'<svg xmlns="http://w3.org" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
        '<rect width="100%" height="100%" fill="#0d1117" rx="10"/>',
        '<rect x="10" y="10" width="880" height="400" fill="none" stroke="#30363d" stroke-width="1.5" rx="8"/>',
        '<text x="450" y="38" fill="#f0f6fc" font-family="Arial, sans-serif" font-size="16" font-weight="bold" text-anchor="middle" letter-spacing="1">GAUDI-VORTEX-THERMODYNAMICS  •  M504 : G168 : k24 : k21</text>',
        '<line x1="30" y1="52" x2="870" y2="52" stroke="#21262d" stroke-width="1"/>',
        # Left panel: Onsager 168-vortex lattice on 7 Z7 orbits
        '<text x="220" y="76" fill="#58a6ff" font-family="Consolas, monospace" font-size="12" font-weight="bold" text-anchor="middle">ONSAGER T &lt; 0 LATTICE (168 VORTICES / 7 ORBITS)</text>',
        f'<circle cx="{cx}" cy="{cy}" r="145" fill="#161b22" stroke="#30363d" stroke-width="1.5"/>',
        f'<circle cx="{cx}" cy="{cy}" r="62" fill="#0d1f3c" fill-opacity="0.6" stroke="#388bfd" stroke-width="1" stroke-dasharray="3,3"/>',
    ]

    # 7 Z7 rings x 24 vortices = 168 vortices
    for r_idx in range(1, 8):
        r = 18 * r_idx
        color = "#58a6ff" if r_idx <= 3 else "#f78166"
        svg.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{color}" stroke-opacity="0.25" stroke-width="0.8"/>')
        phase = (r_idx % 2) * (math.pi / 24.0)
        for k in range(24):
            ang = phase + (2.0 * math.pi * k) / 24.0
            vx = cx + r * math.cos(ang)
            vy = cy + r * math.sin(ang)
            svg.append(f'<circle cx="{vx:.1f}" cy="{vy:.1f}" r="2.1" fill="{color}"/>')

    svg.append(f'<text x="{cx}" y="385" fill="#8b949e" font-family="Consolas, monospace" font-size="11" text-anchor="middle">Core k21 (Cold)  |  Shell k24 (Hot)  |  72 Ω-Resets</text>')

    # Divider
    svg.append('<line x1="450" y1="65" x2="450" y2="395" stroke="#21262d" stroke-width="1.5"/>')

    # Right panel: Ranque-Hilsch radial temperature profile
    svg.append('<text x="670" y="76" fill="#f78166" font-family="Consolas, monospace" font-size="12" font-weight="bold" text-anchor="middle">RANQUE-HILSCH SEPARATION (21 : 24 = 7/8)</text>')
    gx, gy, gw, gh = 500, 100, 340, 230
    svg.append(f'<rect x="{gx}" y="{gy}" width="{gw}" height="{gh}" fill="#161b22" stroke="#30363d" stroke-width="1"/>')
    # Zero line (T_in = +20 C)
    y_zero = gy + gh * 0.52
    svg.append(f'<line x1="{gx}" y1="{y_zero}" x2="{gx+gw}" y2="{y_zero}" stroke="#8b949e" stroke-width="1" stroke-dasharray="4,4"/>')
    svg.append(f'<text x="{gx+gw-6}" y="{y_zero-6}" fill="#8b949e" font-family="Consolas, monospace" font-size="10" text-anchor="end">T_in (+20°C)</text>')

    # Temperature curve T(r) from cold core (-13 C) to hot wall (+49 C)
    pts = []
    for i in range(41):
        u = i / 40.0
        px = gx + u * gw
        # Smooth stratification curve
        t_norm = -0.38 * (1.0 - u**1.7) + 0.44 * (u**2.2)
        py = y_zero - t_norm * gh
        pts.append(f"{px:.1f},{py:.1f}")
    svg.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="#ff7b72" stroke-width="3"/>')
    svg.append(f'<circle cx="{gx}" cy="{y_zero + 0.38*gh:.1f}" r="4.5" fill="#58a6ff"/>')
    svg.append(f'<text x="{gx+10}" y="{y_zero + 0.38*gh + 4:.1f}" fill="#58a6ff" font-family="Consolas, monospace" font-size="11" font-weight="bold">Cold Core (k21): -13.1°C</text>')
    svg.append(f'<circle cx="{gx+gw}" cy="{y_zero - 0.44*gh:.1f}" r="4.5" fill="#ff7b72"/>')
    svg.append(f'<text x="{gx+gw-10}" y="{y_zero - 0.44*gh - 8:.1f}" fill="#ff7b72" font-family="Consolas, monospace" font-size="11" font-weight="bold" text-anchor="end">Hot Shell (k24): +49.0°C</text>')
    svg.append(f'<text x="670" y="385" fill="#8b949e" font-family="Consolas, monospace" font-size="11" text-anchor="middle">Swirl Tilt: 12.0° (Gaudí Arch)  •  P_in = 4.0 bar</text>')
    svg.append('</svg>')

    with open("viz/vortex_thermodynamics_m504.svg", "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    print("SVG generated: viz/vortex_thermodynamics_m504.svg")

if __name__ == "__main__":
    build_svg()
