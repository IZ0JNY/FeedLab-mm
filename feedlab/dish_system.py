# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Ivan De Cesaris, IZ0JNY
"""Real losses and the dish + feed system budget (efficiency, gain, noise, G/T).

Real conductor losses
    Surface resistance of the inner wall from the conductivity of the metal, its plating and its roughness:
    * smooth metal: R_s = sqrt(pi f mu0 / sigma);
    * plating of thickness t over a base metal (two-layer surface impedance, transmission-line model):
      Z_s = Z_1 (Z_2 + Z_1 tanh(g_1 t)) / (Z_1 + Z_2 tanh(g_1 t)),  Z_i = (1 + j) / (sigma_i delta_i),
      g_1 = (1 + j) / delta_1: a plating thinner than about 3 skin depths lets the base metal show through
      (flash gold on nickel, thin silver on brass);
    * roughness: Hammerstad factor K = 1 + (2/pi) atan(1.4 (Rq/delta)^2), Rq ≈ 1.25 Ra (Gaussian profile).
      K saturates at 2: at mm-waves almost every machined surface is there, only polishing brings it down.
    The resistance is applied to the TE11 attenuation of every section of the feed (staircase) and to the
    TE10 attenuation of the rectangular guide between the feed and the preamplifier:
      TE10: alpha = R_s / (b eta0 sqrt(1 - (fc/f)^2)) (1 + 2 b/a (fc/f)^2)        (Pozar, eq. 3.96).
    A loss L at physical temperature T adds (1 - 10^(-L/10)) T of noise and takes the same fraction of gain.

Dish + feed system
    Efficiency = illumination × spillover × phase × cross-pol (from the feed pattern) × blockage (feed or
    subreflector shadow) × surface (Ruze) × ohmic (feed + guide) × mismatch (1 - |S11|^2).
    Antenna temperature from the feed pattern (W1GHZ 2014 approximation, as noise.antenna_temp_prime_focus):
    the power that reaches the dish sees the sky; the spillover sees ground or sky by direction. In prime focus
    the feed looks down at the dish; in a Cassegrain it looks up at the subreflector, so its spillover sees
    mostly sky. The losses then add their own noise in front of the preamplifier.
"""
from __future__ import annotations

import cmath
import math
from dataclasses import dataclass, field

import numpy as np

try:                                   # FeedLab mm with the engine in the FeedLab-core submodule
    from feedlab_core import efficiency, materials, noise, reflector
    from feedlab_core.waveguide import RECT_WG, wavelength_mm
except ImportError:                    # engine still inside this package
    from feedlab import efficiency, materials, noise, reflector
    from feedlab.waveguide import RECT_WG, wavelength_mm

MU0 = 4e-7 * math.pi
ETA0 = 376.730313
C0 = 299_792_458.0
DEG = math.pi / 180.0
CHI11 = 1.84118

SIGMA_SILVER = 6.17e7        # electroplated silver (bulk 6.30e7)
SIGMA_GOLD = 4.10e7
SIGMA_NICKEL = 1.43e7        # magnetic: at GHz its µr falls towards 1; taken as 1 (optimistic)

# plated materials of the catalogue: (plating name, plating sigma, typical thickness µm, base name, base sigma)
PLATED = {
    "Rame argentato (Ag ≥ 3 µm)": ("Ag", SIGMA_SILVER, 3.0, "Cu", 5.80e7),
    "Ottone argentato": ("Ag", SIGMA_SILVER, 3.0, "CuZn", 1.50e7),
    "Rame dorato (Au flash su Ni)": ("Au", SIGMA_GOLD, 0.1, "Ni", SIGMA_NICKEL),
}

# inner finish: label -> Ra (µm); None = the typical roughness stored with the material
FINISHES = {
    "Come da materiale": None,
    "Lucidato a specchio (Ra 0.05 µm)": 0.05,
    "Lucidato (Ra 0.2 µm)": 0.2,
    "Tornito fine (Ra 0.4 µm)": 0.4,
    "Ra 0.8 µm (chiesta al servizio CNC)": 0.8,
    "Fresato di serie (Ra 1.6 µm)": 1.6,
    "Fresato grezzo (Ra 3.2 µm)": 3.2,
    "Stampa 3D metallizzata (Ra 6 µm)": 6.0,
}
RQ_PER_RA = 1.25

# zenith attenuation of the atmosphere at sea level, standard atmosphere with 7.5 g/m³ of water vapour
# (indicative values read from ITU-R P.676 curves; 24 GHz = VK3UM/W5LUA 0.378 dB): GHz -> dB
ZENITH_ATTEN_DB = {10.368: 0.05, 24.048: 0.38, 47.088: 0.40, 76.032: 0.45, 122.25: 1.60, 134.928: 0.90,
                   241.92: 2.20}

# rectangular guides above the WR-5 of the engine (WR-4 / WR-3, 241 GHz)
_EXTRA_WG = {"WR-4": (1.092, 0.546), "WR-3": (0.864, 0.432)}


def skin_depth_um(sigma: float, f_ghz: float) -> float:
    return 1e6 / math.sqrt(math.pi * f_ghz * 1e9 * MU0 * sigma)


def roughness_factor(rq_um: float, sigma: float, f_ghz: float) -> float:
    """Hammerstad: 1 (smooth) … 2 (rough)."""
    d = skin_depth_um(sigma, f_ghz)
    return 1 + 2 / math.pi * math.atan(1.4 * (rq_um / d) ** 2)


def surface_resistance(f_ghz: float, sigma: float, rq_um: float = 0.0, plating_sigma: float | None = None,
                       plating_um: float = 0.0) -> float:
    """R_s (ohm) of a wall: base metal sigma, optional plating (sigma, thickness), RMS roughness Rq.
    The roughness is counted on the skin depth of the outer metal (where the current flows)."""
    w = 2 * math.pi * f_ghz * 1e9

    def zs(s):
        return (1 + 1j) * math.sqrt(w * MU0 / (2 * s))

    if plating_sigma and plating_um > 0:
        d1 = skin_depth_um(plating_sigma, f_ghz) * 1e-6
        z1, z2 = zs(plating_sigma), zs(sigma)
        th = cmath.tanh((1 + 1j) / d1 * plating_um * 1e-6)
        rs = (z1 * (z2 + z1 * th) / (z1 + z2 * th)).real
        outer = plating_sigma
    else:
        rs = zs(sigma).real
        outer = sigma
    return rs * roughness_factor(rq_um, outer, f_ghz)


@dataclass(frozen=True)
class Wall:
    """What the current sees on the inner wall."""
    material: str
    sigma: float
    rq_um: float
    plating: str = ""
    plating_sigma: float | None = None
    plating_um: float = 0.0
    base: str = ""

    def rs(self, f_ghz: float) -> float:
        return surface_resistance(f_ghz, self.sigma, self.rq_um, self.plating_sigma, self.plating_um)

    def rs_smooth(self, f_ghz: float) -> float:
        return surface_resistance(f_ghz, self.sigma, 0.0, self.plating_sigma, self.plating_um)

    def k_rough(self, f_ghz: float) -> float:
        return roughness_factor(self.rq_um, self.plating_sigma or self.sigma, f_ghz)


def wall_for(material: str, finish: str = "Come da materiale", plating_um: float | None = None) -> Wall:
    """Wall of a catalogue material with the chosen finish (and plating thickness for plated materials)."""
    m = materials.MATERIALS[material]
    ra = FINISHES.get(finish)
    rq = m.rq_um if ra is None else ra * RQ_PER_RA
    if material in PLATED:
        name, ps, t0, base, bs = PLATED[material]
        return Wall(material, bs, rq, name, ps, t0 if plating_um is None else plating_um, base)
    return Wall(material, m.sigma, rq)


def te11_db_per_mm(radius_mm: float, f_ghz: float, rs: float) -> float:
    a = radius_mm * 1e-3
    fc = C0 * CHI11 / (2 * math.pi * a) / 1e9
    r = fc / f_ghz
    if r >= 1:
        return float("inf")
    alpha = rs / (a * ETA0 * math.sqrt(1 - r * r)) * (r * r + 1 / (CHI11 ** 2 - 1))
    return 8.686 * alpha * 1e-3


def te10_db_per_mm(a_mm: float, b_mm: float, f_ghz: float, rs: float) -> float:
    a, b = a_mm * 1e-3, b_mm * 1e-3
    fc = C0 / (2 * a) / 1e9
    r = fc / f_ghz
    if r >= 1:
        return float("inf")
    alpha = rs / (b * ETA0 * math.sqrt(1 - r * r)) * (1 + 2 * b / a * r * r)
    return 8.686 * alpha * 1e-3


def rect_dims(wg: str) -> tuple[float, float] | None:
    if wg in RECT_WG:
        w = RECT_WG[wg]
        return w.a_mm, w.b_mm
    return _EXTRA_WG.get(wg)


def suggest_wg(f_ghz: float) -> list[str]:
    """Rectangular guides for the band (WR-4 / WR-3 above the WR-5 range when the engine lacks them)."""
    out = [w.name for w in RECT_WG.values() if w.f_lo_ghz <= f_ghz <= w.f_hi_ghz]
    if f_ghz > 220:
        out += [n for n in _EXTRA_WG if n not in out]
    return out


def feed_loss_db(sections, f_ghz: float, wall: Wall) -> float:
    """TE11 conductor loss (dB) along the staircase [(radius_mm, length_mm)], sections below cut-off skipped."""
    rs = wall.rs(f_ghz)
    tot = 0.0
    for r, L in sections:
        a = te11_db_per_mm(r, f_ghz, rs)
        if not math.isinf(a):
            tot += a * L
    return tot


def guide_loss_db(wg: str, length_mm: float, f_ghz: float, wall: Wall) -> float:
    d = rect_dims(wg)
    if not d or length_mm <= 0:
        return 0.0
    a = te10_db_per_mm(d[0], d[1], f_ghz, wall.rs(f_ghz))
    return 0.0 if math.isinf(a) else a * length_mm


def loss_noise_k(loss_db: float, t_phys_k: float) -> float:
    return (1 - 10 ** (-loss_db / 10)) * t_phys_k


def default_zenith_atten_db(f_ghz: float) -> float:
    k = min(ZENITH_ATTEN_DB, key=lambda f: abs(f - f_ghz))
    return ZENITH_ATTEN_DB[k] if abs(k - f_ghz) < 0.1 * f_ghz else float(
        np.interp(f_ghz, list(ZENITH_ATTEN_DB), list(ZENITH_ATTEN_DB.values())))


def default_surface_rms_mm(f_ghz: float) -> float:
    """Starting value for the RMS error of the dish surface: λ/30 (≈ 0.75 dB Ruze loss), at most 0.3 mm."""
    return round(min(0.3, wavelength_mm(f_ghz) / 30), 3)


def antenna_temp(p, fD: float, elev_deg: float, t_sky: float, t_ground: float = 290.0,
                 looks_up: bool = False, n_phi: int = 180) -> float:
    """Pattern-integrated antenna temperature at the feed port (before the losses).
    looks_up=False: prime focus / offset (the feed looks down at the dish);
    looks_up=True: Cassegrain (the feed looks up at the subreflector)."""
    if not looks_up:
        return noise.antenna_temp_prime_focus(p, fD, elev_deg, t_sky, t_ground, n_phi=n_phi)
    t, A, B = efficiency._normalise(p)
    psi0 = reflector.half_angle_from_fD(fD) * DEG
    phi = np.linspace(0, 2 * math.pi, n_phi, endpoint=False)
    TT, PP = np.meshgrid(t, phi, indexing="ij")
    P = np.abs(A)[:, None] ** 2 * np.cos(PP) ** 2 + np.abs(B)[:, None] ** 2 * np.sin(PP) ** 2
    el = elev_deg * DEG
    x = np.sin(TT) * np.cos(PP); z = np.cos(TT)
    vert = z * math.sin(el) + x * math.cos(el)
    T_dir = np.where(vert > 0, t_sky, t_ground)
    T_eff = np.where(TT <= psi0, t_sky, T_dir)
    w = np.sin(TT)
    return float(np.sum(P * T_eff * w) / np.sum(P * w))


@dataclass
class Budget:
    f_ghz: float
    D_mm: float
    fD: float
    config: str                        # prime | offset | cassegrain
    factors: dict = field(default_factory=dict)     # name -> efficiency (0…1)
    eta: float = 0.0
    gain_dbi: float = 0.0
    feed_loss_db: float = 0.0
    guide_loss_db: float = 0.0
    feed_loss_smooth_db: float = 0.0
    guide_loss_smooth_db: float = 0.0
    rs_ohm: float = 0.0
    k_rough: float = 1.0
    skin_um: float = 0.0
    t_sky: float = 0.0
    t_ant_ext: float = 0.0             # from the pattern, at the feed aperture
    t_loss: float = 0.0                # noise added by feed + guide losses
    t_ant: float = 0.0                 # at the preamplifier input
    t_rx: float = 0.0
    t_sys: float = 0.0
    g_over_t: float = 0.0
    edge_taper_db: float = 0.0
    block_ratio: float = 0.0

    @property
    def eta_db(self) -> float:
        return 10 * math.log10(max(self.eta, 1e-12))


def budget(p, f_ghz: float, D_mm: float, fD: float, config: str, wall: Wall, sections=(),
           block_diam_mm: float = 0.0, surface_rms_mm: float = 0.0, wg: str | None = None,
           guide_mm: float = 0.0, s11_db: float | None = None, elev_deg: float = 30.0,
           zenith_atten_db: float | None = None, t_amb_c: float = 15.0, t_ground: float = 290.0,
           nf_db: float = 1.0, rect_feed: tuple | None = None) -> Budget:
    """Whole dish + feed system at one frequency. p: feed pattern; D_mm, fD: dish (f/D equivalent seen by the
    feed for offset and Cassegrain); block_diam_mm: feed (prime) or subreflector (Cassegrain) diameter."""
    lam = wavelength_mm(f_ghz)
    blk = block_diam_mm / D_mm if config in ("prime", "cassegrain") and block_diam_mm > 0 else 0.0
    e = efficiency.dish_efficiency(p, fD, blk)
    t_phys = 273.15 + t_amb_c
    def _feed(w):
        if rect_feed:
            a = te10_db_per_mm(rect_feed[0], rect_feed[1], f_ghz, w.rs(f_ghz))
            return 0.0 if math.isinf(a) else a * rect_feed[2]
        return feed_loss_db(sections, f_ghz, w)

    fl = _feed(wall)
    gl = guide_loss_db(wg, guide_mm, f_ghz, wall) if wg else 0.0
    smooth = Wall(wall.material, wall.sigma, 0.0, wall.plating, wall.plating_sigma, wall.plating_um, wall.base)
    fl0 = _feed(smooth)
    gl0 = guide_loss_db(wg, guide_mm, f_ghz, smooth) if wg else 0.0
    eta_ohm = 10 ** (-(fl + gl) / 10)
    mism = 1 - 10 ** (s11_db / 10) if s11_db is not None else 1.0
    ruze = reflector.ruze(surface_rms_mm, lam) if surface_rms_mm > 0 else 1.0
    factors = {"illumination": e.illumination, "spillover": e.spillover, "phase": e.phase,
               "polarization": e.polarization, "blockage": e.blockage, "surface": ruze,
               "ohmic": eta_ohm, "mismatch": mism}
    eta = float(np.prod(list(factors.values())))
    za = default_zenith_atten_db(f_ghz) if zenith_atten_db is None else zenith_atten_db
    tsky = noise.sky_temp(elev_deg, za, t_amb_c=t_amb_c, f_ghz=f_ghz)
    text = antenna_temp(p, fD, elev_deg, tsky, t_ground, looks_up=(config == "cassegrain"))
    tloss = loss_noise_k(fl + gl, t_phys)
    tant = text * eta_ohm + tloss
    trx = noise.receiver_temp(nf_db)
    G = reflector.gain_dbi(D_mm, lam, max(eta, 1e-6))
    return Budget(f_ghz, D_mm, fD, config, factors, eta, G, fl, gl, fl0, gl0, wall.rs(f_ghz), wall.k_rough(f_ghz),
                  skin_depth_um(wall.plating_sigma or wall.sigma, f_ghz), tsky, text, tloss, tant, trx, tant + trx,
                  G - 10 * math.log10(tant + trx), e.edge_taper_db, blk)
