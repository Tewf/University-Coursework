#!/usr/bin/env python3
"""Recomputes the notebooks' measured results for the ComplementMath1 page.

Reads the R sources under code/ and writes web/data.json next to this script,
so every curve and number the page draws comes from this folder's own files:

  * the Fourier partial sums of f(x) = alpha*x + 1 on [-pi, pi]
    (code/TravauxRendre.qmd, part 1): the coefficients are the same integrals
    the notebook's integrate() calls evaluate, done here by composite Simpson;
  * the three-sine mix, its samples and its spectrum
    (code/TP2_TransformeeDeFourierEtTraitementDuSignal.qmd, sections 5.1 to
    5.6): the deterministic part of signaln, sampled on the notebook's own
    grid and transformed by a direct DFT with R's fft() convention;
  * the fishing models (code/TravauxRendre.qmd, part 2): y' = r*y*(1 - y/K)
    minus either an effort E*y^2 or a fixed quota Q, re-solved by classical
    Runge-Kutta 4 on the notebook's output grid.

Standard library only, deterministic. Run from the repository root:

    python3 Bachelor/L3/S5/ComplementMath1/web/build.py
"""
from __future__ import annotations

import json
import math
import re
from pathlib import Path

UNIT = Path(__file__).resolve().parent.parent
WEB = UNIT / "web"
PI = math.pi


def grab(pattern: str, text: str, name: str) -> str | tuple[str, ...]:
    m = re.search(pattern, text)
    if not m:
        raise SystemExit(f"could not find {name} in the source (pattern {pattern!r})")
    return m.groups() if m.re.groups > 1 else m.group(1)


# ---------------------------------------------------------------- Fourier ---
travaux = (UNIT / "code" / "TravauxRendre.qmd").read_text(encoding="utf-8")

alpha = float(grab(r"alpha <- ([\d.]+)", travaux, "alpha"))
n_points = int(grab(r"x_vals <- seq\(-pi, pi, length\.out = (\d+)\)", travaux, "the grid size"))


def coeff(n: int, panels: int = 4000) -> complex:
    """c_n = (1/2pi) integral over [-pi, pi] of f(x) exp(-i n x) dx, by composite Simpson."""
    def f(x: float) -> complex:
        return (alpha * x + 1) * complex(math.cos(n * x), -math.sin(n * x))

    h = 2 * PI / panels
    total = f(-PI) + f(PI)
    for j in range(1, panels):
        total += (4 if j % 2 else 2) * f(-PI + j * h)
    return total * h / 3 / (2 * PI)


coefficients = []
for n in range(0, 21):
    c = coeff(n)
    # closed forms the quadrature must reproduce, or the build stops
    expect = 1.0 if n == 0 else 1j * alpha * (-1) ** n / n
    if abs(c - expect) > 1e-9:
        raise SystemExit(f"coefficient c_{n} off its closed form: {c} vs {expect}")
    coefficients.append([round(c.real, 12), round(c.imag, 12)])


def partial(x: float, order: int) -> float:
    re_c0, im_c0 = coefficients[0]
    s = re_c0  # f real, so the constant term is real too
    for k in range(1, order + 1):
        re_c, im_c = coefficients[k]
        # c_k e^{ikx} + conj(c_k) e^{-ikx} = 2 Re(c_k e^{ikx})
        s += 2 * (re_c * math.cos(k * x) - im_c * math.sin(k * x))
    return s


xs = [-PI + i * (2 * PI) / (n_points - 1) for i in range(n_points)]
s20 = [partial(x, 20) for x in xs]
f_right = alpha * PI + 1          # value the periodic extension jumps down from
jump = 2 * alpha * PI             # height of that jump
overshoot = 100 * (max(s20) - f_right) / jump

fourier = {
    "alpha": alpha,
    "n_points": n_points,
    "coefficients": coefficients,
    "jump": round(jump, 4),
    "overshoot_pct": round(overshoot, 2),
}

# ----------------------------------------------------------------- signal ---
tp2_name = "TP2_TransforméeDeFourierEtTraitementDuSignal.qmd"
tp2 = (UNIT / "code" / tp2_name).read_text(encoding="utf-8")

t_end, step = (float(g) for g in grab(r"discr <- seq\(0, ([\d.]+), ([\d.]+)\)", tp2, "the sampling grid"))
fine_step = float(grab(r"discrn <- seq\(0, [\d.]+, ([\d.]+)\)", tp2, "the fine step"))
signal_line = grab(r"signaln <- (sin\(discrn \* pi\).*)", tp2, "the signal formula")
noise_sd = float(grab(r"\+ ([\d.]+) \* rnorm", signal_line, "the noise amplitude"))
take_every = int(grab(r"signale <- signaln\[seq\(1, length\(signaln\), (\d+)\)\]", tp2, "the sampling stride"))
threshold = float(grab(r"fftf\[Mod\(fftf\) < ([\d.]+)\] <- 0", tp2, "the filter threshold"))
freq_scale = float(grab(r"\(0:\(length\(fftc\) - 1\)\) / ([\d.]+)", tp2, "the frequency scale"))

# sin(discrn * pi) + 0.5 * sin(discrn * 3 * pi) - 2.5 * sin(discrn * 4 * pi + 9)
components = []
for sign, amp, mult, phase in re.findall(
        r"([+-]?)\s*([\d.]*)\s*\*?\s*sin\(discrn \* (?:(\d+) \* )?pi(?: \+ ([\d.]+))?\)", signal_line):
    a = (float(amp) if amp else 1.0) * (-1 if sign == "-" else 1)
    components.append({"amp": a, "mult": int(mult or 1), "phase": float(phase or 0.0)})
if len(components) != 3:
    raise SystemExit(f"expected three sine components, parsed {len(components)}")


def mix(t: float) -> float:
    return sum(c["amp"] * math.sin(c["mult"] * PI * t + c["phase"]) for c in components)


times = [round(i * step, 6) for i in range(int(round(t_end / step)) + 1)]
samples = [round(mix(t), 6) for t in times]
n = len(times)
fft = []
for k in range(n):  # R's fft(): X_k = sum_j x_j exp(-2 pi i j k / N)
    re_part = sum(samples[j] * math.cos(-2 * PI * j * k / n) for j in range(n))
    im_part = sum(samples[j] * math.sin(-2 * PI * j * k / n) for j in range(n))
    fft.append([round(re_part, 6), round(im_part, 6)])

signal = {
    "t_end": t_end,
    "step": step,
    "fine_step": fine_step,
    "components": components,
    "noise_sd": noise_sd,
    "take_every": take_every,
    "threshold": threshold,
    "freq_scale": freq_scale,
    "times": times,
    "samples": samples,
    "fft": fft,
}

# ------------------------------------------------------------- the models ---
y0 = float(grab(r"y0 <- ([\d.]+); K", travaux, "y0"))
K = float(grab(r"K <- ([\d.]+)", travaux, "K"))
r_effort = float(grab(r"r <- ([\d.]+)", travaux, "r for the effort model"))
t_end_model, model_step = (float(g) for g in
                           grab(r"discr <- seq\(0, ([\d.]+), ([\d.]+)\)", travaux, "the model grid"))
e_lo = float(grab(r"pE1 <- c\(r=r, K=K, E=([\d.]+)\)", travaux, "the low effort"))
e_hi = float(grab(r"pE2 <- c\(r=r, K=K, E=([\d.]+)\)", travaux, "the high effort"))
r_quota = float(grab(r"r_q <- ([\d.]+)", travaux, "r for the quota model"))
q_hi = float(grab(r"pQ1 <- c\(r=r_q, K=K, Q=([\d.]+)\)", travaux, "the high quota"))
q_lo = float(grab(r"pQ2 <- c\(r=r_q, K=K, Q=([\d.]+)\)", travaux, "the low quota"))

SUB = 10  # Runge-Kutta substeps between two output points


def solve(rhs):
    """RK4 on the notebook's output grid; the curve stops at zero, where the stock is extinct."""
    times_m = [round(i * model_step, 6) for i in range(int(round(t_end_model / model_step)) + 1)]
    ys, y, extinct_t = [y0], y0, None
    for i in range(len(times_m) - 1):
        t, t_next = times_m[i], times_m[i + 1]
        h = (t_next - t) / SUB
        for j in range(SUB):
            if extinct_t is not None:
                break
            tj = t + j * h
            k1 = rhs(tj, y)
            k2 = rhs(tj + h / 2, y + h / 2 * k1)
            k3 = rhs(tj + h / 2, y + h / 2 * k2)
            k4 = rhs(tj + h, y + h * k3)
            y_new = y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
            if y > 0 >= y_new:
                extinct_t = round(tj + h * y / (y - y_new), 4)
                y_new = 0.0
            y = y_new
        ys.append(round(y, 6))
    if extinct_t is not None:
        return times_m, ys, extinct_t, None
    # the equilibrium the trajectory eases onto: the root of rhs(., y) the end sits nearest
    grid = [K * i / 4000 for i in range(1, 4001)]
    roots = []
    for a, b in zip(grid, grid[1:]):
        ga, gb = rhs(0.0, a), rhs(0.0, b)
        if ga == 0:
            roots.append(a)
        elif ga * gb < 0:
            lo, hi = a, b
            for _ in range(60):
                mid = (lo + hi) / 2
                if rhs(0.0, lo) * rhs(0.0, mid) <= 0:
                    hi = mid
                else:
                    lo = mid
            roots.append((lo + hi) / 2)
    steady = min(roots, key=lambda rr: abs(rr - ys[-1])) if roots else None
    return times_m, ys, None, round(steady, 2) if steady is not None else None


scenarios = []
for label, r, extra, kind in [
    (f"Effort E = {e_lo}", r_effort, e_lo, "effort"),
    (f"Effort E = {e_hi}", r_effort, e_hi, "effort"),
    (f"Quota Q = {q_hi}", r_quota, q_hi, "quota"),
    (f"Quota Q = {q_lo}", r_quota, q_lo, "quota"),
]:
    if kind == "effort":
        rhs = lambda t, y, r=r, E=extra: r * y * (1 - y / K) - E * y * y
    else:
        rhs = lambda t, y, r=r, Q=extra: r * y * (1 - y / K) - Q
    times_m, ys, extinct_t, steady = solve(rhs)
    record = {"label": label, "kind": kind, "r": r, "K": K, "y0": y0,
              "E" if kind == "effort" else "Q": extra}
    if extinct_t is not None:
        record["extinct_t"] = extinct_t
    if steady is not None:
        record["steady"] = steady
    scenarios.append({"times": times_m, "values": ys, **record})

peche = {"t_end": t_end_model, "step": model_step, "scenarios": scenarios}

# ------------------------------------------------------------------ write ---
data = {"fourier": fourier, "signal": signal, "peche": peche}
out = WEB / "data.json"
out.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"wrote {out.relative_to(UNIT.parent.parent)}: "
      f"{len(coefficients)} Fourier coefficients, {len(samples)} samples, "
      f"{len(scenarios)} model runs; overshoot {fourier['overshoot_pct']}%")
