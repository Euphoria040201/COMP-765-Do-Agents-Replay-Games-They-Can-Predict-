"""Independent re-implementation of the vertical dynamics stated in the paper.
Checks (a) case-study peak heights, (b) the two v0 thresholds, (c) the closed form."""
import math
R, G, B, TARGET, TMAX = 0.996, 0.48, 3.2, 69.0, 60

def peak(v0, boost_frame=None):
    h, v, best = 0.0, v0, 0.0
    for t in range(1, TMAX + 1):
        u = B if (boost_frame == t) else 0.0   # boost only applies while airborne (loop breaks on landing)
        h = h + v + u
        v = R * (v + u) - G
        if h <= 0:
            break
        best = max(best, h)
    return best

def v0(p, deg):
    return (3.8 + 11 * p) * math.sin(math.radians(deg))

def threshold(boost_frame):
    lo, hi = 0.0, 20.0
    for _ in range(80):
        mid = (lo + hi) / 2
        if peak(mid, boost_frame) >= TARGET: hi = mid
        else: lo = mid
    return hi

def closed_form_peak(v0_, boost):
    A = lambda t: (1 - R**t) / (1 - R)
    best = 0.0
    for t in range(1, TMAX + 1):
        h = v0_ * A(t) - G * (t - A(t)) / (1 - R)
        if boost and t >= 12: h += B * A(t - 11)
        if h <= 0: break
        best = max(best, h)
    return best

cases = {  # id: (pull, angle, reported coast peak, reported boost peak)
 "test-01": (0.4178, 46.27, 40.11, 56.21),
 "test-07": (0.4136, 47.05, 40.67, 57.03),
 "test-04": (0.7379, 33.22, 46.07, 65.03),
 "test-10": (0.7394, 37.89, 57.37, 81.17),
}
for k, (p, a, rc, rb) in cases.items():
    c, b = peak(v0(p, a)), peak(v0(p, a), 12)
    print(f"{k}: v0={v0(p,a):.4f} coast {c:.2f} (paper {rc}) boost {b:.2f} (paper {rb}) "
          f"closed-form {closed_form_peak(v0(p,a),False):.2f}/{closed_form_peak(v0(p,a),True):.2f} "
          f"labels {int(c>=TARGET)}{int(b>=TARGET)}")
print("coast threshold v0 =", round(threshold(None), 4), "(paper 8.0764)")
print("boost@12 threshold v0 =", round(threshold(12), 4), "(paper 6.7322)")
print("test-01 boost shortfall =", round(TARGET - peak(v0(0.4178,46.27),12), 2), "(paper 12.79)")
print("bar width px for p=0.4178:", round(237*0.4178))
