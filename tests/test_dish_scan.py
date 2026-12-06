"""Scan of a real dish (feedlab/dish_scan.py): readers, best-fit paraboloid (prime focus and offset), RMS, Ruze,
zones and 3D view."""
import math
import struct

import numpy as np
import pytest

from feedlab import dish_scan as ds
from feedlab_core import reflector


@pytest.fixture(scope="module")
def prime():
    return ds.make_test_scan(D=500, f=300, h=0, n=8000, rms_um=40, bumps=(), tilt_deg=(25, 10), seed=1)


@pytest.fixture(scope="module")
def offset():
    return ds.make_test_scan(D=600, f=360, h=60, n=8000, rms_um=40, bumps=((0.3, 0.2, 0.1, 200.0),),
                             tilt_deg=(40, 15), seed=2)


def test_fit_prime_focus(prime):
    s = ds.fit(prime)
    assert s.kind == "prime"
    assert s.f_mm == pytest.approx(300, rel=2e-3)
    assert s.D_mm == pytest.approx(500, rel=5e-3)
    assert s.fD == pytest.approx(0.6, rel=5e-3)
    assert 1000 * s.rms_normal_mm == pytest.approx(40, rel=0.1)
    # focus: f from the vertex along the axis
    assert np.linalg.norm(s.focus - s.vertex) == pytest.approx(s.f_mm)


def test_fit_offset(offset):
    s = ds.fit(offset)
    assert s.kind == "offset"
    assert s.f_mm == pytest.approx(360, rel=2e-3)
    assert s.D_mm == pytest.approx(600, rel=5e-3)
    assert s.H_mm - s.D_mm / 2 == pytest.approx(60, abs=3)
    g = reflector.offset_geometry(360, 600, 60)
    assert s.fD == pytest.approx(g.fD_equiv, rel=1e-2)
    assert s.focus_to_rim_low_mm == pytest.approx(math.hypot(60, 60 ** 2 / 1440 - 360), rel=1e-2)


def test_outliers_dropped(prime):
    P = np.vstack([prime, prime[:40] + [0, 0, 30.0]])          # stray points 30 mm off the surface
    s = ds.fit(P)
    assert s.n_points - s.n_used >= 40
    assert 1000 * s.rms_normal_mm < 50


def test_ruze_and_smoothing(offset):
    s = ds.fit(offset)
    lam = 299.792458 / 122.25
    assert s.ruze_db(122.25) == pytest.approx(10 * math.log10(reflector.ruze(s.rms_hpl_mm, lam)))
    assert s.rms_hpl_mm < s.rms_normal_mm                         # cos(ψ/2) ≤ 1
    sm = s.smoothed(s.D_mm / 60)
    assert sm.rms_hpl_mm < s.rms_hpl_mm                           # the scanner noise goes away
    assert sm.rms_hpl_mm > 0.01                                   # the 200 µm bump stays


def test_zones(offset):
    s = ds.fit(offset)
    z = s.zones(122.25)
    assert sum(d["share"] for d in z) == pytest.approx(1.0)
    assert sum(d["area"] for d in z) == pytest.approx(1.0)
    assert z[0]["share"] >= z[-1]["share"]
    assert z[0]["ring"] in (1, 2) and z[0]["sector"] in (0, 1)   # the bump at +x, +y


def _check(pts, ref):
    assert len(pts) == len(np.unique(np.round(ref, 3), axis=0))
    assert np.allclose(np.sort(pts[:, 0]), np.sort(ref[:, 0]), atol=1e-3)


def test_readers(tmp_path):
    P = np.round(ds.make_test_scan(D=300, f=150, n=300, seed=5), 3)
    _check(ds.read_points(ds.to_ply(P), "a.ply"), P)
    _check(ds.read_points(ds.to_xyz(P), "a.xyz"), P)
    ply_ascii = ("ply\nformat ascii 1.0\nelement vertex %d\nproperty float x\nproperty float y\nproperty float z\n"
                 "property uchar red\nend_header\n" % len(P) + "\n".join(f"{a} {b} {c} 255" for a, b, c in P)).encode()
    _check(ds.read_points(ply_ascii, "a.PLY"), P)
    obj = ("# scan\n" + "\n".join(f"v {a} {b} {c}" for a, b, c in P) + "\nf 1 2 3\n").encode()
    _check(ds.read_points(obj, "a.obj"), P)
    csv_it = ("x;y;z\n" + "\n".join(f"{a};{b};{c}".replace(".", ",") for a, b, c in P)).encode()
    _check(ds.read_points(csv_it, "a.csv"), P)
    csv = ("x,y,z\n" + "\n".join(f"{a},{b},{c}" for a, b, c in P)).encode()
    _check(ds.read_points(csv, "a.CSV"), P)
    pts = ("%d\n" % len(P) + "\n".join(f"{a} {b} {c} 0.5 12 34 56" for a, b, c in P)).encode()
    _check(ds.read_points(pts, "a.pts"), P)
    tris = P[: len(P) // 3 * 3].reshape(-1, 3, 3)
    stl = b"\0" * 80 + struct.pack("<I", len(tris)) + b"".join(
        struct.pack("<3f", 0, 0, 1) + t.astype("<f4").tobytes() + b"\0\0" for t in tris)
    _check(ds.read_points(stl, "a.stl"), tris.reshape(-1, 3))
    stl_a = ("solid s\n" + "".join("facet normal 0 0 1\nouter loop\n" + "".join(f"vertex {a} {b} {c}\n" for a, b, c in t)
                                   + "endloop\nendfacet\n" for t in tris) + "endsolid s\n").encode()
    _check(ds.read_points(stl_a, "a.stl"), tris.reshape(-1, 3))


def test_reader_errors():
    with pytest.raises(ds.ScanError):
        ds.read_points(b"1 2 3\n", "a.xyz")
    with pytest.raises(ds.ScanError):
        ds.read_points(b"abc", "a.dwg")


def test_units():
    P = ds.make_test_scan(D=800, f=400, n=500)
    assert ds.guess_unit(P) == "mm"
    assert ds.guess_unit(P / 1000) == "m"
    assert ds.guess_unit(P / 10) == "cm"
    s = ds.fit(P / 1000 * ds.UNITS["m"])
    assert s.f_mm == pytest.approx(400, rel=5e-3)


def test_not_a_dish():
    rng = np.random.default_rng(0)
    with pytest.raises(ds.ScanError):                              # a cloud, not a surface
        ds.fit(rng.random((2000, 3)) * 500)
    with pytest.raises(ds.ScanError):                              # a flat plate
        ds.fit(np.column_stack([rng.random(2000) * 500, rng.random(2000) * 500, rng.normal(0, 0.01, 2000)]))


def test_figure(offset):
    fig = ds.figure(ds.fit(offset), 122.25, "µm", 100)
    assert fig.data[0].type == "mesh3d" and len(fig.data[0].i) > 1000
    assert fig.data[1].z[0] == pytest.approx(360, rel=5e-3)


def test_offered_from_47_ghz():
    assert 24.048 < ds.MIN_BAND_GHZ < 47.088
