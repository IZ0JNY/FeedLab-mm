"""Rebuild the example projects of «📘 Apri esempio» (folder esempi/ of the public repository, one feed per band).

The examples are not in the installer: mm-FeedLab downloads esempi/index.json and the chosen file from
raw.githubusercontent.com (feedlab_core.examples). Every file carries its author («Progettato da», "designer").
241 GHz: only W2IMU or Skobelev (Ivan, 2026-12-05).

    python tools/build_examples.py            # from the repository root
"""
import json
import os
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
os.environ["FEEDLAB_CONFIG"] = tempfile.mkdtemp(prefix="feedlab_examples_")   # the author below, not the PC's
import feedlab  # noqa: E402,F401  (FeedLab-core on the path)
from feedlab_core import author, geometry, plate, project, waveguide, wizard  # noqa: E402

AUTHOR = {"name": "Ivan", "callsign": "IZ0JNY"}
OUT = ROOT / "esempi"
MAT = "Alluminio 6082/6061 T6"
# band, GHz, feed, prime-focus dish Ø mm, f/D, surface rms mm; title it/en
EXAMPLES = [
    ("3 cm", 10.368, "ve4ma", 1200.0, 0.40, 0.5,
     ("Feed VE4MA (choke), parabola 1,2 m f/D 0,40, guida WR-90 con piastrina λ/4",
      "VE4MA feed (choke), 1.2 m dish f/D 0.40, WR-90 waveguide with λ/4 plate")),
    ("1.2 cm", 24.048, "iz0jny", 1000.0, 0.55, 0.2,
     ("Feed Dual-Flare IZ0JNY, parabola 1 m f/D 0,55, guida WR-42 con piastrina λ/4",
      "IZ0JNY Dual-Flare feed, 1 m dish f/D 0.55, WR-42 waveguide with λ/4 plate")),
    ("6 mm", 47.088, "chaparral", 600.0, 0.40, 0.1,
     ("Feed Chaparral 3 anelli, parabola 60 cm f/D 0,40, guida WR-22 con piastrina λ/4",
      "3-ring Chaparral feed, 60 cm dish f/D 0.40, WR-22 waveguide with λ/4 plate")),
    ("4 mm", 76.032, "pickett_potter", 600.0, 0.60, 0.06,
     ("Feed Pickett-Potter, parabola 60 cm f/D 0,60, guida WR-12 con piastrina λ/4",
      "Pickett-Potter feed, 60 cm dish f/D 0.60, WR-12 waveguide with λ/4 plate")),
    ("2.5 mm", 122.25, "skobelev", 450.0, 0.55, 0.04,
     ("Feed Skobelev dual-mode, parabola 45 cm f/D 0,55, guida WR-8 con piastrina λ/4",
      "Skobelev dual-mode feed, 45 cm dish f/D 0.55, WR-8 waveguide with λ/4 plate")),
    ("2 mm", 134.928, "w2imu_oe2igl", 450.0, 0.60, 0.035,
     ("Feed W2IMU (calcolo OE2IGL), parabola 45 cm f/D 0,60, guida WR-8 con piastrina λ/4",
      "W2IMU feed (OE2IGL calculation), 45 cm dish f/D 0.60, WR-8 waveguide with λ/4 plate")),
    ("1.2 mm", 241.92, "w2imu", 300.0, 0.60, 0.02,
     ("Feed W2IMU dual-mode, parabola 30 cm f/D 0,60, guida WR-4 con piastrina λ/4",
      "W2IMU dual-mode feed, 30 cm dish f/D 0.60, WR-4 waveguide with λ/4 plate")),
]


def build_one(f, kind, D, fD, rms):
    geo = geometry.build(kind, f, fD=fD)
    wg = waveguide.suggest_rect_wg(f)[0]
    rr = float(round(max(min(2.0, 0.08 * waveguide.RECT_WG[wg].a_mm), plate.machining(f)["tool_r"]), 2))
    S = {"f_ghz": f, "dish": wizard.dish_from_prime(D, fD), "feed_kind": kind, "material": MAT, "overrides": {},
         "fd_design": fD, "wr_wg": wg, "plate_rf": ("V", float(round(2 * geo.r_input, 3)), rr, True),
         "lab_scenario": {"elev_deg": 30.0, "rms_mm": rms}}
    return project.build(S, geo, fD)


def _it(x: float, nd: int) -> str:
    return f"{x:.{nd}f}".replace(".", ",")


def main():
    author.save(**AUTHOR)
    OUT.mkdir(exist_ok=True)
    index = []
    for band, f, kind, D, fD, rms, (t_it, t_en) in EXAMPLES:
        p = build_one(f, kind, D, fD, rms)
        assert p["designer"] == AUTHOR and "error" not in p.get("results", {}), p.get("results")
        assert "error" not in (p.get("plate") or {}), p.get("plate")
        p.pop("openems", None)                                      # simulations of this PC: not in an example
        name = f"{f:g}GHz_{kind}_{D / 10:g}cm_fD{fD:.2f}.feedlab.json"
        (OUT / name).write_text(json.dumps(p, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        r = p["results"]
        index.append({"file": name, "f_mhz": round(f * 1000.0, 3), "band": band, "feed_kind": kind,
                      "title": {"it": t_it, "en": t_en},
                      "description": {"it": f"Efficienza {100 * r['eta']:.0f} %, guadagno {_it(r['gain_dbi'], 1)} dBi, "
                                            f"G/T {_it(r['g_over_t'], 1)} dB/K a 30° di elevazione, superficie "
                                            f"della parabola {_it(rms, 3)} mm RMS.",
                                      "en": f"Efficiency {100 * r['eta']:.0f} %, gain {r['gain_dbi']:.1f} dBi, "
                                            f"G/T {r['g_over_t']:.1f} dB/K at 30° elevation, dish surface "
                                            f"{rms:.3f} mm RMS."},
                      **AUTHOR})
        print(name, f"eta {100 * r['eta']:.1f} %  G {r['gain_dbi']:.1f} dBi")
    (OUT / "index.json").write_text(json.dumps({"examples": index}, indent=1, ensure_ascii=False) + "\n",
                                    encoding="utf-8")


if __name__ == "__main__":
    main()
