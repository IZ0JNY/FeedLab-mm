"""Feed imported from a STEP file (feedlab_core.step_import, Progetto feed → «Feed importato da file STEP").

The built-in feeds are exported to STEP and imported back: the imported profile must give the same feed (same
dimensions, same openEMS model). Turned, flipped, inch and square-flange files must work; files that are not bodies
of revolution must be refused with a clear message."""
import json

import pytest

pytest.importorskip("cadquery")

from feedlab_core import cad, geometry, openems_sim, step_import  # noqa: E402

CASES = [("w2imu", 24.048, 0.6), ("ve4ma", 24.048, 0.6), ("axial_corrugated", 47.088, 0.38),
         ("pickett_potter", 76.032, 0.6), ("skobelev", 241.92, 0.6), ("iz0jny", 24.048, 0.6)]


def _step(tmp_path, wp, name):
    import cadquery as cq
    p = tmp_path / f"{name}.step"
    cq.exporters.export(wp, str(p), exportType="STEP")
    return p


@pytest.mark.parametrize("kind,f,fd", CASES)
def test_round_trip_gives_the_same_feed(tmp_path, kind, f, fd):
    g = geometry.build(kind, f, fD=fd)
    p = cad.export_step(g, tmp_path / f"{kind}.step")
    sf = step_import.import_step(p, f)
    G = sf.geo
    assert G.kind == "step_import" and not sf.flipped and sf.outer_round
    for a in ("r_input", "r_aperture", "z_aperture", "outer_radius"):
        assert getattr(G, a) == pytest.approx(getattr(g, a), abs=1e-6), a
    # same metal: the imported section revolved has the volume of the original solid
    assert cad.solid(G).val().Volume() == pytest.approx(cad.solid(g).val().Volume(), rel=1e-6)
    assert step_import.has_rings(G) == (kind in ("ve4ma", "axial_corrugated"))


def test_openems_model_is_the_same(tmp_path):
    g = geometry.build("w2imu", 24.048, fD=0.6)
    G = step_import.import_step(cad.export_step(g, tmp_path / "w.step"), 24.048).geo
    a, b = openems_sim.geometry_payload(g), openems_sim.geometry_payload(G)
    for k in ("r_input", "z_aperture", "outer_radius", "r_aperture", "r_fine"):
        assert a[k] == pytest.approx(b[k], abs=1e-6)
    cfg = openems_sim.DeepConfig()
    assert cfg.cells_per_lambda == 100
    sa = openems_sim.make_deep_script(g, tmp_path / "a", cfg)
    sb = openems_sim.make_deep_script(G, tmp_path / "b", cfg)
    ca = json.loads((sa.parent / "feed.json").read_text())["config"]
    cb = json.loads((sb.parent / "feed.json").read_text())["config"]
    assert ca == cb


def test_turned_flipped_inch_and_square_flange(tmp_path):
    import cadquery as cq
    g = geometry.build("w2imu", 24.048, fD=0.6)
    s = cad.solid(g)
    ref = (g.r_input, g.r_aperture, g.z_aperture)

    def same(sf):
        return (sf.geo.r_input, sf.geo.r_aperture, sf.geo.z_aperture) == pytest.approx(ref, abs=1e-6)

    assert same(step_import.import_step(_step(tmp_path, s.rotate((0, 0, 0), (1, 1, 0), 37).translate((5, -3, 12)), "rot"), 24.048))
    fl = step_import.import_step(_step(tmp_path, s.rotate((0, 0, 0), (1, 0, 0), 180).translate((0, 0, 100)), "flip"), 24.048)
    assert same(fl) and fl.flipped
    # the user can turn it back (input = wide end): then the bore starts wide
    back = step_import.import_step(tmp_path / "flip.step", 24.048, flip=False)
    assert back.geo.r_input == pytest.approx(g.r_aperture, abs=1e-6)
    # inch file: OpenCascade converts to mm
    from OCP.Interface import Interface_Static
    from OCP.STEPControl import STEPControl_AsIs, STEPControl_Writer
    Interface_Static.SetCVal_s("write.step.unit", "INCH")
    try:
        w = STEPControl_Writer()
        w.Transfer(s.val().wrapped, STEPControl_AsIs)
        w.Write(str(tmp_path / "inch.step"))
    finally:
        Interface_Static.SetCVal_s("write.step.unit", "MM")
    inch = step_import.import_step(tmp_path / "inch.step", 24.048)
    assert same(inch) and inch.unit == "inch"
    sq = s.union(cq.Workplane("XY").rect(30, 30).extrude(3).cut(cq.Workplane("XY").circle(g.r_input).extrude(3))) \
          .cut(cq.Workplane("XY").rect(22, 22, forConstruction=True).vertices().circle(1.6).extrude(3))
    sqf = step_import.import_step(_step(tmp_path, sq, "square"), 24.048)
    assert same(sqf) and not sqf.outer_round


def test_not_round_files_are_refused(tmp_path):
    import cadquery as cq
    g = geometry.build("w2imu", 24.048, fD=0.6)
    s = cad.solid(g)
    bad = {
        "fin": s.union(cq.Workplane("XY").center(3, 0).rect(2, 0.5).extrude(10)),       # metal in the bore, between cuts
        "rect": cq.Workplane("XY").rect(12, 8).extrude(30).cut(cq.Workplane("XY").rect(10, 6).extrude(30)),
        "rod": cq.Workplane("XY").circle(5).extrude(20),
    }
    for name, wp in bad.items():
        with pytest.raises(step_import.StepImportError) as e:
            step_import.import_step(_step(tmp_path, wp, name), 24.048)
        assert e.value.msg
    with pytest.raises(step_import.StepImportError):
        step_import.import_step(b"not a step file", 24.048)


def test_feed_type_and_project_carry_the_file(tmp_path):
    """geometry.build("step_import", step=<sha>) like any feed; the project file carries the STEP bytes."""
    from feedlab_core import i18n, project
    g = geometry.build("pickett_potter", 76.032, fD=0.6)
    data = cad.export_step(g, tmp_path / "pp.step").read_bytes()
    sha = step_import.register(data, "pp.step")
    G = geometry.build("step_import", 76.032, fD=0.5, wall=3.0, step=sha)
    assert G.r_aperture == pytest.approx(g.r_aperture, abs=1e-6)
    assert i18n.tr(geometry.feed_name("step_import"), "en") == "Feed imported from a STEP file"
    assert "step_import" not in geometry.FEED_TYPES              # never in the wizard or the design-rule lists
    from feedlab_core.wizard import dish_from_prime
    S = {"f_ghz": 76.032, "dish": dish_from_prime(600, 0.6), "feed_kind": "step_import", "material": "Ottone CuZn39Pb3",
         "overrides": {"step_import": {"step": sha}}}
    p = project.build(S, G, 0.6, with_sweep=False)
    assert p["inputs"]["step_file"]["name"] == "pp.step"
    txt = project.to_json(p)
    step_import.REGISTRY.clear()
    step_import._CACHE.clear()
    S2 = {}
    project.apply(S2, project.load(txt.encode() if isinstance(txt, str) else txt))
    assert S2["feed_kind"] == "step_import" and sha in step_import.REGISTRY
    G2 = geometry.build("step_import", 76.032, **S2["overrides"]["step_import"])
    assert G2.z_aperture == pytest.approx(g.z_aperture, abs=1e-6)


@pytest.mark.parametrize("f,wg,dc,steps,build,pt", [(47.088, "WR-22", 4.85, 1, None, None),
                                                    (47.088, "WR-22", 4.85, 1, None, 4.0),
                                                    (76.032, "WR-12", 2.9, 2, "stack", 4.0),
                                                    (122.25, "WR-8", 1.9, 3, "stack", None)])
def test_plate_round_trip(tmp_path, f, wg, dc, steps, build, pt):
    """A plate designed by FeedLab, exported to STEP and imported: same windows (WR side first), same thickness."""
    from feedlab_core import plate
    p = plate.design_plate(f, wg, dc, steps=steps, build=build, plate_t=pt)
    plate.export_step(p, tmp_path / "pl.step")
    q = step_import.import_plate(tmp_path / "pl.step")
    want = p.sections if p.sections else [{"a": p.a, "b": p.b, "r": p.corner_r, "t": p.thickness}]
    assert len(q.sections) == len(want)
    for s, w in zip(q.sections, want):
        assert (s["a"], s["b"], s["corner_r"]) == pytest.approx((w["a"], w["b"], w["r"]), abs=1e-4)
        assert s["thickness"] == pytest.approx(w["t"], abs=0.01)
    pay = step_import.plate_payload(q, wg, dc)
    assert pay["body_t"] == pytest.approx(p.body_t or p.thickness, abs=0.01)
    if pt:
        assert q.pocket and q.pocket[0] == pytest.approx(dc, abs=1e-3)


def test_plate_with_boss(tmp_path):
    """Round plate Ø28.6 × 1.3 with a Ø12.7 × 0.5 boss and a 5.54 × 3.60 R1.5 window through both (a 47 GHz plate
    on a UG-383 flange): the window is 1.8 mm long, and the openEMS model uses 1.8."""
    import cadquery as cq
    win = cq.Workplane("XY").workplane(offset=-1).slot2D(5.54, 3.60).extrude(4)
    body = (cq.Workplane("XY").circle(14.3).extrude(1.3)
            .union(cq.Workplane("XY").workplane(offset=-0.5).circle(6.35).extrude(0.5))
            .cut(win).cut(cq.Workplane("XY").polarArray(11.9, 0, 360, 4).circle(1.2).extrude(1.3)))
    q = step_import.import_plate(_step(tmp_path, body, "boss"))
    assert (q.a, q.b, q.corner_r, q.thickness, q.body_t) == pytest.approx((5.54, 3.60, 1.80, 1.80, 1.30), abs=1e-3)
    assert q.shape == "round" and q.outer == pytest.approx(28.6, abs=1e-3)
    assert any("Spallatura" in m for m, _ in q.notes)
    pay = step_import.plate_payload(q, "WR-22", 4.85)
    assert pay["thickness"] == pay["body_t"] == pytest.approx(1.8, abs=1e-3)
