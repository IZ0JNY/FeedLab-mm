"""Stepped transformer in the matching plate (1/2/3 windows, Ivan 2026-12-05): synthesis, machining limits, pieces."""
import pytest

from feedlab_core import openems_sim, plate


def test_one_step_is_the_classic_plate():
    p = plate.design_plate(10.368, "WR-90", 29.378, "V")
    assert p.steps == 1 and p.build == "one"
    assert p.sections == [{"a": p.a, "b": p.b, "r": p.corner_r, "t": p.thickness}]
    assert "sections" not in openems_sim.plate_payload(p)          # one-step jobs and caches unchanged


@pytest.mark.parametrize("f, wg, d", [(47.088, "WR-22", 4.6), (122.25, "WR-8", 1.8), (241.92, "WR-4", 1.0)])
@pytest.mark.parametrize("n", [2, 3])
def test_steps_ladder(f, wg, d, n):
    one = plate.design_plate(f, wg, d)
    p = plate.design_plate(f, wg, d, steps=n)
    assert p.steps == n and p.build == ("two_sides" if n == 2 else "stack")
    assert p.thickness == pytest.approx(sum(q["t"] for q in p.sections))
    from feedlab_core.waveguide import RECT_WG
    bs = [RECT_WG[wg].b_mm] + [q["b"] for q in p.sections] + [d]
    assert all(b1 > b0 for b0, b1 in zip(bs, bs[1:]))               # b climbs from the WR to the circular Ø
    if n == 3:                                                      # binomial: the middle window = the λ/4 plate
        assert p.sections[1]["a"] == pytest.approx(one.a) and p.sections[1]["t"] == pytest.approx(one.thickness)


def test_binomial_fractions():
    assert plate._binomial_fracs(1) == [0.5]
    assert plate._binomial_fracs(2) == [0.25, 0.75]
    assert plate._binomial_fracs(3) == [0.125, 0.5, 0.875]


def test_machining_limits_and_tolerance():
    p = plate.design_plate(241.92, "WR-3", 1.0, corner_r_mm=0.05, steps=2)
    assert p.tolerance == 0.005 and p.tool_r == 0.10
    assert any("sotto la fresa" in w for w in p.machining)
    assert plate.design_plate(122.25, "WR-8", 1.8).tolerance > 0.005     # ±0.005 only above 200 GHz
    st = plate.design_plate(241.92, "WR-4", 1.0, steps=3)
    assert not st.machining and "spine" in plate.stack_note(st)


def test_pieces_and_solids():
    pytest.importorskip("cadquery")
    for n, npieces in ((1, 1), (2, 1), (3, 3)):
        p = plate.design_plate(241.92, "WR-4", 1.0, steps=n, holes="metric")
        assert len(p.pieces()) == npieces
        sols = plate.plate_solids(p)
        assert len(sols) == npieces and all(s.val().isValid() for s in sols)
        assert sum(z1 - z0 for z0, z1, _ in p.pieces()) == pytest.approx(p.body_t or p.thickness)
    two = plate.design_plate(241.92, "WR-4", 1.0, steps=2)
    assert [two.side_of(i) for i in range(2)] == ["wr", "feed"]
