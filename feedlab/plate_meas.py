# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Ivan De Cesaris, IZ0JNY
"""Plate corrected from the measured S11: the VNA measures, at the WR flange, the complex S11 of the feed with a
plate of known aperture a and thickness t (the plate of the formula at the first pass); the sensitivity of S11 to
a and t comes from the openEMS plate-and-feed job of the same feed (feedlab_core.plate_opt: the plate of the
formula and its two steps in a and t, plus the Newton/Broyden runs). One Newton step gives the a, t that cancel the
measured S11 at f0; mill, measure again and repeat if it is not low enough.

A line model of the plate alone (feedlab.mmtol.PlateModel) is not enough here: checked on the 47-134 GHz Pickett
jobs at 100 cells/λ, the plate it finds is at −23…−31 dB in openEMS (the optimum −44…−46 dB); with the openEMS
sensitivity one step from the plate of the formula gives −31…−44 dB."""
from __future__ import annotations

import math

import numpy as np

MIN_RUNS = 3


def db(g) -> float:
    return 20.0 * math.log10(abs(g) + 1e-15)


def sensitivity(runs: list[dict]) -> tuple[complex, complex] | None:
    """(dS11/da, dS11/dt) per mm, complex, from the openEMS runs of a plate-and-feed job (a, t, s11_re, s11_im):
    the plane through them (least squares). None with fewer than 3 runs or runs all on one line."""
    rr = [r for r in runs or [] if r.get("s11_re") is not None and r.get("s11_im") is not None]
    if len(rr) < MIN_RUNS:
        return None
    A = np.array([[1.0, float(r["a"]), float(r["t"])] for r in rr])
    if np.linalg.matrix_rank(A - A.mean(axis=0) * [0, 1, 1]) < 3:
        return None
    S = np.array([complex(r["s11_re"], r["s11_im"]) for r in rr])
    c, *_ = np.linalg.lstsq(A, S, rcond=None)
    return complex(c[1]), complex(c[2])


def floor_db(runs: list[dict], best: float = -60.0) -> float:
    """How low the prediction can be trusted: the rms distance of the openEMS runs from the plane of the
    sensitivity (never below the best run of the job, nor below `best`)."""
    rr = [r for r in runs or [] if r.get("s11_re") is not None and r.get("s11_im") is not None]
    if len(rr) < MIN_RUNS + 1:
        return -40.0
    A = np.array([[1.0, float(r["a"]), float(r["t"])] for r in rr])
    S = np.array([complex(r["s11_re"], r["s11_im"]) for r in rr])
    c, *_ = np.linalg.lstsq(A, S, rcond=None)
    res = float(np.sqrt(np.mean(np.abs(A @ c - S) ** 2)))
    low = min(db(complex(r["s11_re"], r["s11_im"])) for r in rr)
    return float(max(db(res), low, best))


def at_f0(f_ghz, s11, f0: float) -> complex:
    """The complex S11 of a measurement at f0 (linear interpolation of real and imaginary part)."""
    f = np.asarray(f_ghz, float)
    g = np.asarray(s11, complex)
    if not (f[0] <= f0 <= f[-1]):
        raise ValueError("f0 fuori dalla misura")
    return complex(np.interp(f0, f, g.real), np.interp(f0, f, g.imag))


def correct(g_meas: complex, a: float, t: float, sens: tuple[complex, complex], max_rel: float = 0.15,
            floor: float = -40.0) -> dict:
    """New aperture and thickness that cancel g_meas (S11 at f0 measured with the plate a, t): solve
    g_meas + Sa·Δa + St·Δt = 0 (real 2×2). A step over max_rel of a or t is cut (and flagged): the plane of the
    sensitivity holds near the plate of the job, not far from it."""
    sa, st = sens
    J = np.array([[sa.real, st.real], [sa.imag, st.imag]])
    if abs(np.linalg.det(J)) < 1e-12:
        raise ValueError("sensibilità singolare")
    d = np.linalg.solve(J, [-g_meas.real, -g_meas.imag])
    k = min(1.0, max_rel * a / max(abs(d[0]), 1e-12), max_rel * t / max(abs(d[1]), 1e-12))
    d = d * k
    return {"a": float(a + d[0]), "thickness": float(t + d[1]), "da": float(d[0]), "dt": float(d[1]),
            "cut": k < 1.0, "meas_f0_db": db(g_meas), "pred_f0_db": max(db(g_meas + sa * d[0] + st * d[1]), floor),
            "floor_db": floor}


def predicted(f_ghz, s11, res: dict, sens: tuple[complex, complex]) -> np.ndarray:
    """The S11 curve expected with the corrected plate: the measured one moved by the same change at every
    frequency (the sensitivity at f0; fair over the EME band ±2 %)."""
    sa, st = sens
    return np.asarray(s11, complex) + sa * res["da"] + st * res["dt"]


def clip_db(g, floor: float) -> np.ndarray:
    """|S11| in dB, not below the floor of the prediction (a first-order null is not a real −100 dB)."""
    return np.maximum(20 * np.log10(np.abs(np.asarray(g, complex)) + 1e-15), floor)


def band_max_db(f_ghz, s11, f0: float, half: float, floor: float = -300.0) -> float:
    f = np.asarray(f_ghz, float)
    m = np.abs(f / f0 - 1.0) <= half + 1e-12
    if not m.any():
        return float("nan")
    return float(clip_db(np.asarray(s11, complex)[m], floor).max())
