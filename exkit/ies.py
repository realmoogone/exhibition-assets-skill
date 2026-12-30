"""Parametric IES photometry (LM-63-2002, type C). A design approximation, not a lab measurement."""
import math

def curve(beam, field):
    """Relative intensity by angle: 50% at half the beam angle, 10% at half the field angle."""
    if not 4 <= beam < field <= 170: raise ValueError("need 4 <= beam < field <= 170 degrees")
    k = math.log(math.log(10)/math.log(2))/math.log(field/beam); return lambda t: math.exp(-math.log(2)*(t/(beam/2))**k) if t < 90 else 0.

def symmetric(lumens=1000, beam=24, field=None, watts=12, name="EXKIT-SPOT"):
    if lumens <= 0 or watts <= 0: raise ValueError("lumens and watts must be positive")
    f = curve(beam, field or min(170, beam*1.8)); step = .5 if beam < 20 else 1.
    A = [i*step for i in range(int(90/step)+1)]; I = [f(a) for a in A]
    k = lumens/_flux(A, I); return _file(name, lumens, watts, A, [0.], [[i*k for i in I]])

def wallwash(lumens=2000, peak=35, spread=50, across=80, watts=20, name="EXKIT-WALLWASH"):
    """Asymmetric: the peak is tilted 'peak' degrees towards C0, the wall side."""
    A = [i*2.5 for i in range(37)]; H = [i*10. for i in range(19)]; rows = []
    for h in H:
        r = []
        for a in A:
            x, y = math.sin(math.radians(a))*math.cos(math.radians(h)), math.sin(math.radians(a))*math.sin(math.radians(h)); z = math.cos(math.radians(a))
            r.append(math.exp(-math.log(2)*(((math.degrees(math.atan2(x, z))-peak)/(spread/2))**2+(math.degrees(math.asin(y))/(across/2))**2)) if a < 90 else 0.)
        rows.append(r)
    tot = sum(_flux(A, r)/(2*math.pi)*math.radians(10)*(1 if 0 < i < 18 else .5) for i, r in enumerate(rows))*2
    return _file(name, lumens, watts, A, H, [[i*lumens/tot for i in r] for r in rows])

def _flux(A, I): return sum(2*math.pi*(math.cos(math.radians(a))-math.cos(math.radians(b)))*(i+j)/2 for a, b, i, j in zip(A, A[1:], I, I[1:]))

def _file(name, lm, w, A, H, rows):
    wrap = lambda v: "\n".join(" ".join(v[i:i+10]) for i in range(0, len(v), 10))
    return "\n".join(["IESNA:LM-63-2002", "[TEST] Generated, not measured", "[TESTLAB] none", "[ISSUEDATE] 2026", "[MANUFAC] exkit parametric", f"[LUMCAT] {name}", f"[LUMINAIRE] {name}", "TILT=NONE",
        f"1 {lm:g} 1 {len(A)} {len(H)} 1 2 0.08 0.08 0", f"1 1 {w:g}", wrap([f"{a:g}" for a in A]), wrap([f"{h:g}" for h in H])]+[wrap([f"{i:.2f}" for i in r]) for r in rows])+"\n"
