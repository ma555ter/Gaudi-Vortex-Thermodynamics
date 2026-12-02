import math
import os
import cadquery as cq

OUTPUT_DIR = "cad_vortex_tube/artifacts"
os.makedirs(OUTPUT_DIR, exist_ok=True)

CHAMBER_INNER_R = 42.0
CHAMBER_OUTER_R = 52.0
CHAMBER_HEIGHT = 36.0
NUM_NOZZLES = 24
COLD_ORIFICE_R = 10.5
HOT_OUTLET_R = 12.0
SWIRL_TILT_DEG = 12.0

def build_vortex_swirl_chamber() -> cq.Workplane:
    body = cq.Workplane("XY").circle(CHAMBER_OUTER_R).extrude(CHAMBER_HEIGHT)
    inner_bore = cq.Workplane("XY").workplane(offset=6.0).circle(CHAMBER_INNER_R).extrude(CHAMBER_HEIGHT - 12.0)
    body = body.cut(inner_bore)

    cold_hole = cq.Workplane("XY").circle(COLD_ORIFICE_R).extrude(6.0)
    hot_hole = cq.Workplane("XY").workplane(offset=CHAMBER_HEIGHT - 6.0).circle(HOT_OUTLET_R).extrude(6.0)
    body = body.cut(cold_hole).cut(hot_hole)

    for k in range(NUM_NOZZLES):
        ang_deg = k * (360.0 / NUM_NOZZLES)
        rad = math.radians(ang_deg)
        tx = (CHAMBER_INNER_R - 1.0) * math.cos(rad)
        ty = (CHAMBER_INNER_R - 1.0) * math.sin(rad)
        dx, dy = -math.sin(rad), math.cos(rad)
        dz = math.tan(math.radians(SWIRL_TILT_DEG))

        nozzle_plane = cq.Plane(
            origin=(tx, ty, CHAMBER_HEIGHT / 2.0),
            xDir=(math.cos(rad), math.sin(rad), 0),
            normal=(dx, dy, dz)
        )
        slot = cq.Workplane(nozzle_plane).circle(1.6).extrude(25.0)
        body = body.cut(slot)

    plenum = cq.Workplane("XY").workplane(offset=10.0).circle(CHAMBER_OUTER_R + 8.0).circle(CHAMBER_OUTER_R - 0.5).extrude(16.0)
    body = body.union(plenum)

    inlet = (
        cq.Workplane("YZ")
        .workplane(offset=CHAMBER_OUTER_R - 2.0)
        .center(0, CHAMBER_HEIGHT / 2.0)
        .circle(5.5)
        .extrude(18.0)
    )
    return body.cut(inlet)

if __name__ == "__main__":
    chamber = build_vortex_swirl_chamber()
    cq.exporters.export(chamber, os.path.join(OUTPUT_DIR, "gaudi_vortex_chamber_k24_k21.step"))
    print("Exported gaudi_vortex_chamber_k24_k21.step")
