"""
LevelHead v2 - gravity-powered, 2-axis self-levelling drink holder
Zero-G Hacks 2026 - theme: DEFYING GRAVITY

Parametric CadQuery model, all dimensions in mm.
USE coordinates: Z up, rim plane z = 0, sleeve hangs down (-Z),
mounting arm points to +X, the handlebar runs along Y.

Prints
  A. GIMBAL  - one print-in-place job, three captive bodies:
       sleeve      : holds the drink, swings about X (roll) inside the inner ring
       inner ring  : swings about Y (pitch) inside the frame
       frame       : fixed outer ring + arm + female dovetail receiver
  B. CLAMP BODY - V-block saddle + ratchet buckle + male dovetail rail
  C. STRAP      - toothed ratchet strap (zip-tie style), adjusts to 22-35 mm bars
No screws, glue, tape or hardware.
"""
import math
import cadquery as cq

# ---------------- gimbal parameters ----------------
H_TOP, H_BOT = 12.0, 8.0     # ring height above / below the pivot plane
H = H_TOP + H_BOT            # 20 mm rings
ZP = -H_TOP                  # pivot plane z = -12
GAP = 1.0                    # radial running gap between nested bodies

SLEEVE_ID_TOP = 92.0         # bore at the rim  (clears 90 mm paper-cup rims)
SLEEVE_ID_BOT = 72.0         # bore at the seat (tapers like a paper cup)
WALL = 2.4                   # 6 perimeters @ 0.4 mm
SLEEVE_DEPTH = 110.0         # rim -> bottom
SEAT_R_IN = 27.0             # bottom lip inner radius (drain / push-out hole)
BAND_T = 7.5                 # sleeve top band radial thickness (houses sockets)
RING_W = 7.0                 # inner ring radial width
FRAME_W = 7.0                # frame ring radial width
TOP_CHAMF = 4.0              # outer top chamfers keep corners inside the swing sphere
RING_RELIEF = 4.0            # 45 deg relief on the inner-ring lower bore (roll clearance)

PIN_BASE_R = 6.0             # 45 deg cone pin: support-free
PIN_TIP_R = 1.2
PIN_EMBED = 1.0
PIN_CLEAR = 0.50             # normal clearance pin <-> socket (audit M4: was 0.40; slicer gap was 0.27 mm)

# rotation stops: a sector lug on the moving body rides in a wider sector notch
STOP_ROLL = 20.0             # deg, sleeve vs inner ring (about X)
STOP_PITCH = 28.0            # deg, inner ring vs frame (about Y)
LUG_HALF = 12.0              # lug half-angle (deg)
LUG_RHO = (8.5, 12.0)        # lug radial band measured from the pivot axis
NOTCH_RHO = (7.9, 16.0)
LUG_PROTRUDE = 3.2           # lug crosses 2.2 mm into the outer body (stop contact face)
NOTCH_CLEAR = 0.6            # radial clearance lug <-> notch floor


# audit M8: drink-retention leaves near the seat (grip 62-66 mm container bases, resist bounce-out)
N_LEAF_ANGLES = (45.0, 135.0, 225.0, 315.0)
LEAF_T = 1.0                 # leaf thickness (flexes in the layer plane when printed rim-down)
LEAF_GAMMA = 40.0            # leaf direction, degrees off the inward radial (toward tangential)
LEAF_R0 = 41.0               # root start radius (inside the wall; trimmed to the outer skin)
LEAF_TIP_R = 30.5            # free radius of the leaf tip (containers are 31-33 mm here)
LEAF_Z = (-98.0, -75.0)      # leaf span in use z; upper edge slopes 45 deg = lead-in + support-free

DT_NECK, DT_DEPTH, DT_CLEAR = 25.0, 3.0, 0.25   # audit M7: neck was 10 -> rail tip now reaches the bed when printed

R_BAND_IN = SLEEVE_ID_TOP / 2                  # 46
R_BAND_OUT = R_BAND_IN + BAND_T                # 53.5
R_IR_IN = R_BAND_OUT + GAP                     # 54.5
R_IR_OUT = R_IR_IN + RING_W                    # 61.5
R_FR_IN = R_IR_OUT + GAP                       # 62.5
R_FR_OUT = R_FR_IN + FRAME_W                   # 69.5
ARM_W = 22.0
RX_X0, RX_X1 = 88.0, 106.0
RX_W, RX_DEPTH, SLOT_LEN = 42.0, 34.0, 30.0   # audit M7: was 30 (wider slot needs wider receiver)


def ring(r_in, r_out, z0, z1):
    return cq.Workplane("XY").workplane(offset=z0).circle(r_out).circle(r_in).extrude(z1 - z0)


def cone(base, direction, r_base, r_tip):
    s = cq.Solid.makeCone(r_base, r_tip, r_base - r_tip, cq.Vector(*base), cq.Vector(*direction))
    return cq.Workplane("XY").add(s)


def _dir(axis, s):
    return (s, 0, 0) if axis == "X" else (0, s, 0)


def pin_pair(axis, r_base):
    out = None
    for s in (1, -1):
        d = _dir(axis, s)
        p = cone((d[0] * r_base, d[1] * r_base, ZP), (-d[0], -d[1], 0), PIN_BASE_R, PIN_TIP_R)
        out = p if out is None else out.union(p)
    return out


def socket_pair(axis, r_base):
    k = PIN_CLEAR * math.sqrt(2)
    out = None
    for s in (1, -1):
        d = _dir(axis, s); rb = r_base + 2.0
        p = cone((d[0] * rb, d[1] * rb, ZP), (-d[0], -d[1], 0), PIN_BASE_R + 2.0 + k, 0.3)
        out = p if out is None else out.union(p)
    return out


def sector_x(x0, x1, rho0, rho1, half_deg, n=24):
    """Annular sector about the X axis through (0,0,ZP), centred on +Z, spanning x0..x1."""
    a = math.radians(half_deg)
    ts = [-a + 2 * a * i / n for i in range(n + 1)]
    pts = [(rho1 * math.sin(t), ZP + rho1 * math.cos(t)) for t in ts]
    pts += [(rho0 * math.sin(t), ZP + rho0 * math.cos(t)) for t in reversed(ts)]
    return cq.Workplane("YZ", origin=(x0, 0, 0)).polyline(pts).close().extrude(x1 - x0)


def sector_pair(axis, x0, x1, rho0, rho1, half_deg):
    s = sector_x(x0, x1, rho0, rho1, half_deg)
    s = s.union(s.mirror("YZ"))
    if axis == "Y":
        s = s.rotate((0, 0, 0), (0, 0, 1), 90)
    return s


# ---------------- sleeve ----------------
Z_BAND_BOT = -H
Z_CH_BOT = Z_BAND_BOT - (R_BAND_OUT - (R_BAND_IN + WALL))
Z_BOT = -SLEEVE_DEPTH
R_IN_SEAT = SLEEVE_ID_BOT / 2                       # 36
Z_SEAT_TOP = Z_BOT + 10.0                           # -100
Z_SEAT_BOT = Z_SEAT_TOP - (R_IN_SEAT - SEAT_R_IN)   # -109


def sleeve_inner_r(z):
    if z >= Z_CH_BOT:
        return R_BAND_IN
    if z >= Z_SEAT_TOP:
        return R_IN_SEAT + (R_BAND_IN - R_IN_SEAT) * (z - Z_SEAT_TOP) / (Z_CH_BOT - Z_SEAT_TOP)
    return max(SEAT_R_IN, R_IN_SEAT - (Z_SEAT_TOP - z))


def make_sleeve():
    pts = [(R_BAND_IN, 0.0), (R_BAND_OUT - TOP_CHAMF, 0.0), (R_BAND_OUT, -TOP_CHAMF),
           (R_BAND_OUT, Z_BAND_BOT), (R_BAND_IN + WALL, Z_CH_BOT), (R_IN_SEAT + WALL, Z_BOT),
           (SEAT_R_IN, Z_BOT), (SEAT_R_IN, Z_SEAT_BOT), (R_IN_SEAT, Z_SEAT_TOP), (R_BAND_IN, Z_CH_BOT)]
    s = cq.Workplane("XZ").polyline(pts).close().revolve(360, (0, 0, 0), (0, 1, 0))
    s = s.cut(socket_pair("X", R_IR_IN + PIN_EMBED))
    s = s.union(sector_pair("X", R_BAND_OUT - 4.0, R_BAND_OUT + LUG_PROTRUDE, *LUG_RHO, LUG_HALF))
    s = s.union(make_leaves())                                  # audit M8
    return s



def leaf_geometry():
    """(s_wall, s_tip) along a leaf, measured from its root point."""
    g = math.radians(LEAF_GAMMA)
    def rad(sv): return math.hypot(LEAF_R0 - sv * math.cos(g), sv * math.sin(g))
    def solve(rt):
        lo, hi = 0.0, LEAF_R0 * math.cos(g)      # radius decreases monotonically up to here
        for _ in range(60):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if rad(mid) > rt else (lo, mid)
        return lo
    r_bore_top = sleeve_inner_r(LEAF_Z[1])
    return solve(r_bore_top), solve(LEAF_TIP_R)


def make_leaves():
    g = math.radians(LEAF_GAMMA)
    s_w, s_tip = leaf_geometry()
    d = (-math.cos(g), math.sin(g)); n = (-d[1], d[0])
    z0, z1 = LEAF_Z
    pts = [(LEAF_R0 + n[0] * LEAF_T / 2, n[1] * LEAF_T / 2), (LEAF_R0 - n[0] * LEAF_T / 2, -n[1] * LEAF_T / 2)]
    pts += [(pts[1][0] + d[0] * s_tip, pts[1][1] + d[1] * s_tip), (pts[0][0] + d[0] * s_tip, pts[0][1] + d[1] * s_tip)]
    leaf = cq.Workplane("XY").workplane(offset=z0).polyline(pts).close().extrude(z1 - z0)
    # 45 deg upper edge: material only below z = z1 - (s - s_w)  (in print: grows 1:1 from the wall)
    wp = cq.Workplane(cq.Plane(origin=(LEAF_R0, 0, 0), xDir=(d[0], d[1], 0), normal=(-n[0], -n[1], 0)))  # local y = +Z
    cutter = wp.polyline([(s_w, z1), (s_w + 60, z1 - 60), (s_w + 60, z1 + 20), (s_w, z1 + 20)]).close() \
        .extrude(5, both=True)
    leaf = leaf.cut(cutter)
    env = cq.Workplane("XZ").polyline([(0, 0), (R_BAND_OUT - TOP_CHAMF, 0), (R_BAND_OUT, -TOP_CHAMF),
                                       (R_BAND_OUT, Z_BAND_BOT), (R_BAND_IN + WALL, Z_CH_BOT),
                                       (R_IN_SEAT + WALL, Z_BOT), (0, Z_BOT)]).close().revolve(360, (0, 0, 0), (0, 1, 0))
    leaf = leaf.intersect(env)
    out = None
    for a in N_LEAF_ANGLES:
        l = leaf.rotate((0, 0, 0), (0, 0, 1), a)
        out = l if out is None else out.union(l)
    return out


# ---------------- inner ring ----------------
def make_inner_ring():
    prof = [(R_IR_IN, 0.0), (R_IR_OUT - TOP_CHAMF, 0.0), (R_IR_OUT, -TOP_CHAMF),
            (R_IR_OUT, -H), (R_IR_IN, -H)]
    r = cq.Workplane("XZ").polyline(prof).close().revolve(360, (0, 0, 0), (0, 1, 0))
    # 45 deg relief on the lower bore where the swinging sleeve passes; not at the X pin roots
    relief = (cq.Workplane("XZ").polyline([(R_IR_IN - 1, -H - 1), (R_IR_IN + RING_RELIEF + 1, -H - 1),
                                            (R_IR_IN - 1, -H + RING_RELIEF + 1)]).close()
              .revolve(360, (0, 0, 0), (0, 1, 0)))
    keepbox = (cq.Workplane("XY").workplane(offset=-H - 2)
               .rect(2 * (R_IR_OUT + 2), 2 * (PIN_BASE_R + 3)).extrude(H + 4))
    r = r.cut(relief.cut(keepbox))
    r = r.union(pin_pair("X", R_IR_IN + PIN_EMBED))
    r = r.cut(sector_pair("X", R_IR_IN - 1.0, R_BAND_OUT + LUG_PROTRUDE + NOTCH_CLEAR,
                          *NOTCH_RHO, LUG_HALF + STOP_ROLL))
    r = r.cut(socket_pair("Y", R_FR_IN + PIN_EMBED))
    r = r.union(sector_pair("Y", R_IR_OUT - 4.0, R_IR_OUT + LUG_PROTRUDE, *LUG_RHO, LUG_HALF))
    return r


# ---------------- frame ----------------
def make_frame():
    f = ring(R_FR_IN, R_FR_OUT, -H, 0)
    arm = (cq.Workplane("XY").workplane(offset=-H).center((R_FR_OUT - 3 + RX_X0) / 2, 0)
           .rect(RX_X0 - (R_FR_OUT - 3), ARM_W).extrude(H))
    rx = (cq.Workplane("XY").workplane(offset=-RX_DEPTH).center((RX_X0 + RX_X1) / 2, 0)
          .rect(RX_X1 - RX_X0, RX_W).extrude(RX_DEPTH))
    gus = (cq.Workplane("XZ").polyline([(R_FR_OUT - 1, -H), (RX_X0, -H), (RX_X0, -RX_DEPTH),
                                        (R_FR_OUT + 8, -H)]).close().extrude(ARM_W / 2, both=True))
    f = f.union(arm).union(rx).union(gus)
    f = f.cut(cq.Workplane("XY").workplane(offset=-H - 1).circle(R_FR_IN).extrude(H + 2))
    f = f.union(pin_pair("Y", R_FR_IN + PIN_EMBED))
    f = f.cut(sector_pair("Y", R_FR_IN - 1.0, R_IR_OUT + LUG_PROTRUDE + NOTCH_CLEAR,
                          *NOTCH_RHO, LUG_HALF + STOP_PITCH))
    n = DT_NECK / 2 + DT_CLEAR; w = n + DT_DEPTH
    slot = (cq.Workplane("XY").workplane(offset=-SLOT_LEN)
            .polyline([(RX_X1 + 0.01, -n), (RX_X1 - DT_DEPTH, -w), (RX_X1 - DT_DEPTH, w), (RX_X1 + 0.01, n)])
            .close().extrude(SLOT_LEN + 1))
    return f.cut(slot)


# ---------------- clamp body: 90 deg V-block + ratchet buckle ----------------
CL_X0 = RX_X1 + 0.3
CL_W = 30.0
V_APEX = (CL_X0 + 6.0, 0.0)
CL_X1, CL_ZT, CL_ZB = 136.0, 32.0, -38.0
STRAP_W, STRAP_T, TOOTH_H, TOOTH_P = 14.0, 1.0, 0.8, 2.0
ANCHOR_X = (131.5, 131.5 + STRAP_T + 0.6)
BUCKLE_X = (131.0, 131.0 + STRAP_T + TOOTH_H + 0.8)
PAWL_T, RELIEF_W, PAWL_Z_ROOT = 1.8, 1.2, -27.0
BAR_RANGE = (22.0, 35.0)


def bar_centre(d):
    return (V_APEX[0] + d / 2 * math.sqrt(2), 0.0)


def make_clamp():
    xr = BUCKLE_X[1] + PAWL_T + RELIEF_W + 3.5
    prof = [(CL_X0, CL_ZB), (xr, CL_ZB), (xr, -21.0), (CL_X1, -21.0), (CL_X1, CL_ZT), (CL_X0, CL_ZT)]
    body = cq.Workplane("XZ").polyline(prof).close().extrude(CL_W / 2, both=True)
    L = 60
    body = body.cut(cq.Workplane("XZ").polyline([V_APEX, (V_APEX[0] + L, L), (V_APEX[0] + L, -L)]).close()
                    .extrude(CL_W / 2 + 1, both=True))
    hw = STRAP_W / 2 + 0.4
    body = body.cut(cq.Workplane("XY").center(sum(ANCHOR_X) / 2, 0)
                    .rect(ANCHOR_X[1] - ANCHOR_X[0], 2 * hw).extrude(CL_ZT + 1))
    body = body.cut(cq.Workplane("XY").workplane(offset=CL_ZB - 1).center(sum(BUCKLE_X) / 2, 0)
                    .rect(BUCKLE_X[1] - BUCKLE_X[0], 2 * hw).extrude(-CL_ZB + 1))
    px0, px1 = BUCKLE_X[1], BUCKLE_X[1] + PAWL_T
    zlen = PAWL_Z_ROOT - CL_ZB + 1
    # free the pawl plate: relief behind it + full-width slot in front of it (below the root)
    body = body.cut(cq.Workplane("XY").workplane(offset=CL_ZB - 1).center(px1 + RELIEF_W / 2, 0)
                    .rect(RELIEF_W, CL_W + 2).extrude(zlen))
    body = body.cut(cq.Workplane("XY").workplane(offset=CL_ZB - 1).center(sum(BUCKLE_X) / 2, 0)
                    .rect(BUCKLE_X[1] - BUCKLE_X[0], CL_W + 2).extrude(zlen))
    # pawl tooth: flat locking face down, ramp up -> strap tail can only be pulled DOWN
    tip_x = BUCKLE_X[0] + STRAP_T + 0.15
    zt = CL_ZB + 1.5
    tooth = (cq.Workplane("XZ").polyline([(px0 + 0.01, zt), (tip_x, zt), (px0 + 0.01, zt + 1.6)]).close()
             .extrude(CL_W / 2, both=True))
    tab = (cq.Workplane("XZ").polyline([(px0, CL_ZB + 0.01), (px1, CL_ZB + 0.01), (px1 + 5.0, CL_ZB - 5.0),
                                        (px1 + 5.0, CL_ZB - 7.0), (px0, CL_ZB - 7.0)]).close()
           .extrude(CL_W / 2, both=True))
    body = body.union(tooth).union(tab)
    y0 = DT_NECK / 2 + DT_CLEAR - DT_CLEAR * math.sqrt(2)
    hwx = lambda x: y0 + (RX_X1 - x)
    xa, xb = CL_X0 + 0.01, RX_X1 - DT_DEPTH + 0.3
    rail = (cq.Workplane("XY").workplane(offset=-(SLOT_LEN - 0.3))
            .polyline([(xa, -hwx(xa)), (xb, -hwx(xb)), (xb, hwx(xb)), (xa, hwx(xa))]).close()
            .extrude(SLOT_LEN - 0.3))
    # audit M7: rail trimmed flush with the clamp side faces so its tip edge starts on the bed when printed
    rail = rail.intersect(cq.Workplane("XY").workplane(offset=-SLOT_LEN - 1).center(RX_X1, 0)
                          .rect(20, CL_W).extrude(SLOT_LEN + 2))
    return body.union(rail)


# ---------------- strap (prints flat, teeth up) ----------------
STRAP_L = 165.0


def make_strap():
    head = cq.Workplane("XY").center(2.5, 0).rect(5, STRAP_W + 8).extrude(3.0)
    band = cq.Workplane("XY").center(STRAP_L / 2, 0).rect(STRAP_L, STRAP_W).extrude(STRAP_T)
    s = head.union(band)
    prof = []
    x = 22.0
    while x < STRAP_L - 12:
        prof.append(x); x += TOOTH_P
    pts = [(prof[0], STRAP_T - 0.01)]
    for x in prof:
        pts += [(x, STRAP_T + TOOTH_H), (x + TOOTH_P, STRAP_T - 0.01)]
    teeth = cq.Workplane("XZ").polyline(pts).close().extrude(STRAP_W / 2 - 0.5, both=True)
    tip = (cq.Workplane("XY").polyline([(STRAP_L, -STRAP_W / 2), (STRAP_L + 10, -3), (STRAP_L + 10, 3),
                                        (STRAP_L, STRAP_W / 2)]).close().extrude(STRAP_T))
    return s.union(teeth).union(tip)


def strap_path(d):
    """Installed strap centre-line around a bar of diameter d (render + length check)."""
    cx, cz = bar_centre(d); r = d / 2 + STRAP_T / 2
    xa = ANCHOR_X[0] + STRAP_T / 2 + 0.3
    xb = BUCKLE_X[0] + STRAP_T / 2
    pts = [(xa, CL_ZT + 0.5)]
    # tangent from anchor exit to the bar, wrap around +X side, tangent to the buckle
    def tangent(px, pz, upper):
        dx, dz = px - cx, pz - cz; L = math.hypot(dx, dz)
        base = math.atan2(dz, dx); off = math.acos(min(1, r / L))
        return base - off if upper else base + off
    a1 = tangent(xa, 20.0, True); a2 = tangent(xb, -20.0, False)
    pts.append((xa, 20.0))
    if a2 > a1: a2 -= 2 * math.pi
    for i in range(41):
        a = a1 + (a2 - a1) * i / 40
        pts.append((cx + r * math.cos(a), cz + r * math.sin(a)))
    pts += [(xb, -20.0), (xb, CL_ZB - 15)]
    return pts


if __name__ == "__main__":
    for n, f in [("sleeve", make_sleeve), ("inner_ring", make_inner_ring), ("frame", make_frame),
                 ("clamp", make_clamp), ("strap", make_strap)]:
        p = f().val()
        print(n, "vol %.1f cm3" % (p.Volume() / 1000), "valid", p.isValid(), "solids", len(p.Solids()))


# Executed only inside CQ-editor (show_object is injected there); no effect on exports.
if "show_object" in globals():
    show_object(make_frame(), name="frame  (make_frame)", options={"color": (242, 107, 29)})
    show_object(make_inner_ring(), name="inner_ring  (make_inner_ring)", options={"color": (43, 45, 51)})
    show_object(make_sleeve(), name="sleeve  (make_sleeve)", options={"color": (225, 225, 220)})
    show_object(make_clamp(), name="clamp  (make_clamp)", options={"color": (58, 61, 69)})
    show_object(make_strap().translate((40, -130, -70)), name="strap  (make_strap)", options={"color": (58, 61, 69)})
