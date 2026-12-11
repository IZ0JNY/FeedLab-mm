"""The whole Streamlit app runs without exceptions — without openEMS, and with an (fake) openEMS installed and a
completed simulation, so that the deep-analysis views are rendered too. Skipped where streamlit is missing."""
import json
import os
import re
import subprocess
import sys
from pathlib import Path

import pytest

pytest.importorskip("streamlit")
pytest.importorskip("plotly")
from streamlit.testing.v1 import AppTest  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
FAKE = Path(__file__).resolve().parent / "fake_openems"


def _errors(at):
    return [e.value for e in at.exception]


def _start(at, band="24.048", feed="w2imu"):
    """The app starts blank: choose band, material, dish (catalogue) and feed type like a user."""
    b = next(s for s in at.selectbox if s.label == "Banda")
    b.select(next(o for o in b.options if o.startswith(band))).run()
    at.selectbox(key="material_sel").select("Ottone CuZn39Pb3").run()
    at.selectbox(key="dish_maker").select("Channel Master").run()
    m = at.selectbox(key="dish_model_Channel Master")
    m.select(next(o for o in m.options if "243" in o)).run()
    if feed:
        next(s for s in at.selectbox if s.label == "Tipo di feed").select(feed).run()
    return at


@pytest.fixture
def isolated(tmp_path, monkeypatch):
    monkeypatch.setenv("FEEDLAB_CONFIG", str(tmp_path / "cfg"))
    monkeypatch.setenv("FEEDLAB_HOME", str(tmp_path / "home"))
    monkeypatch.delenv("OPENEMS_INSTALL_PATH", raising=False)
    monkeypatch.setenv("FEEDLAB_LANG", "it")          # CI runners have an English locale
    monkeypatch.setenv("FEEDLAB_NO_UPDATE_CHECK", "1")  # no network call / new-version popup in tests
    monkeypatch.setenv("FEEDLAB_DOWNLOADS", str(tmp_path / "dl"))  # not the real Downloads folder
    monkeypatch.chdir(ROOT)
    return tmp_path


def test_app_runs_without_openems(isolated):
    at = AppTest.from_file(str(ROOT / "feedlab_main.py"), default_timeout=600)
    at.run()
    assert not at.exception, _errors(at)
    text = " ".join(m.value for m in at.markdown) + " ".join(c.value for c in at.caption)
    assert "openEMS" in text
    assert any("Per iniziare seleziona" in i.value for i in at.info)       # blank start: nothing chosen yet
    assert at.selectbox(key="material_sel").value == "Alluminio 6082/6061 T6"   # except the material preset
    _start(at)
    assert not at.exception, _errors(at)
    assert not any("Per iniziare seleziona" in i.value for i in at.info)


def test_app_with_openems_and_results(isolated, monkeypatch):
    from feedlab_core import geometry, openems_local, openems_sim
    monkeypatch.setenv("PYTHONPATH", os.pathsep.join([str(FAKE), str(ROOT)]))
    root = isolated / "oems" / "openEMS"
    root.mkdir(parents=True)
    (root / openems_local.EXE).write_text("")
    openems_local.save_settings(openems_root=str(root), python=sys.executable)
    # one completed job (the feed chosen in _start: W2IMU 24.048 GHz)
    geo = geometry.build("w2imu", 24.048, fD=0.6)
    jd = openems_local.create_job(geo, openems_sim.DeepConfig(cells_per_lambda=15, sphere_step=6), label="smoke")
    r = subprocess.run([sys.executable, "-u", str(jd / json.loads((jd / "job.json").read_text())["script"])], cwd=jd,
                       capture_output=True, text=True, env=os.environ.copy(), timeout=300)
    assert r.returncode == 0, r.stdout + r.stderr
    (jd / "runner.json").write_text(json.dumps({"state": "done"}))
    at = AppTest.from_file(str(ROOT / "feedlab_main.py"), default_timeout=600)
    at.run()
    _start(at)
    assert not at.exception, _errors(at)
    text = " ".join(m.value for m in at.markdown) + " ".join(str(s.value) for s in at.success)
    assert "Binding Python funzionanti" in text
    labels = [m.label for m in at.metric]
    assert "Centro di fase" in labels and "G/T" in labels


def test_mesh_convergence_options(isolated):
    """0.4.30: choosing Mesh convergence raised an error (default 75 cells/λ not among the options; found at 10 GHz,
    which mm-FeedLab no longer has: checked at 24 GHz)."""
    at = AppTest.from_file(str(ROOT / "feedlab_main.py"), default_timeout=600)
    at.run()
    _start(at, "24.048")
    next(r for r in at.radio if r.label == "Tipo di analisi").set_value("Convergenza della mesh").run()
    assert not at.exception, _errors(at)
    ms = next(m for m in at.multiselect if m.label == "Celle per λ")
    assert len(ms.value) == 3


@pytest.mark.parametrize("lang", ["en"])
def test_app_runs_in_every_language(isolated, lang):
    at = AppTest.from_file(str(ROOT / "feedlab_main.py"), default_timeout=600)
    at.session_state["lang"] = lang
    at.run()
    assert not at.exception, _errors(at)
    tabs = [t.label for t in at.tabs]
    assert tabs and not any("Procedura guidata" in t or "Progetto feed" in t for t in tabs), tabs


def test_square_base_choice_in_sidebar(isolated):
    """At 24 GHz the sidebar offers the square base (WR-42 flange, 22.41 mm); the feed is rebuilt with it."""
    from feedlab_core import geometry
    at = AppTest.from_file(str(ROOT / "feedlab_main.py"), default_timeout=600)
    at.run()
    band = next(s for s in at.selectbox if s.label == "Banda")
    band.select(next(o for o in band.options if o.startswith("24.048"))).run()
    base = next(r for r in at.radio if r.label == "Base del feed")
    base.set_value("square").run()
    assert not at.exception, _errors(at)
    assert geometry.BASE == {"shape": "square", "wg": "WR-42", "thickness": None}
    assert any("22.41" in c.value for c in at.caption)
    geometry.BASE.update({"shape": "round", "wg": None})


@pytest.mark.parametrize("band,guides,square", [("24.048", ["WR-42"], True),
                                                ("47.088", ["WR-22", "WR-19"], False), ("76.032", ["WR-12", "WR-10"], False),
                                                ("122.25", ["WR-8", "WR-6"], False), ("134.928", ["WR-8", "WR-6"], False),
                                                ("241.92", ["WR-4", "WR-3"], False)])
def test_waveguide_choice_per_band(isolated, band, guides, square):
    """One waveguide choice in the sidebar, limited to the usual guides of the band: it sizes the matching plate
    (circular → WR) and, for square flanges, allows the square base."""
    from feedlab_core import geometry
    at = AppTest.from_file(str(ROOT / "feedlab_main.py"), default_timeout=600)
    at.run()
    _start(at, band)
    label = "Guida d'onda rettangolare" if square else "Guida d'onda, flangia rotonda"   # round MIL flanges ≥ 47 GHz
    wr = next(s for s in at.selectbox if s.label == label)
    assert list(wr.options) == guides
    wr.select(guides[-1]).run()
    assert not at.exception, _errors(at)
    head = f"**Guida rettangolare:** {guides[-1]}" if square else f"**Guida d'onda:** {guides[-1]}, flangia rotonda"
    assert any(head in m.value for m in at.markdown)   # from 47 GHz the plate tab names the round flange too
    assert any(r.label == "Base del feed" for r in at.radio) == square
    geometry.BASE.update({"shape": "round", "wg": None})


def test_dimension_edit_with_apply_button(isolated):
    """Editing a dimension and pressing "Applica modifiche" rebuilds the feed (e.g. the input guide length)."""
    at = AppTest.from_file(str(ROOT / "feedlab_main.py"), default_timeout=600)
    at.run()
    _start(at, feed="iz0jny")
    # 20 mm: longer than the straight guide the drilled base needs (15.3 mm with the default «plate_screwed»
    # scheme since 9/12; a shorter value is lengthened on purpose, with the note «guida d'ingresso allungata»)
    at.number_input(key="in_iz0jny_input_length").set_value(20.0).run()
    next(b for b in at.button if b.label == "Applica modifiche").click().run()
    assert not at.exception, _errors(at)
    assert at.session_state["overrides"]["iz0jny"]["input_length"] == 20.0
    assert at.number_input(key="in_iz0jny_input_length").value == 20.0


def test_square_flange_feed_counterbore_in_plate_tab(isolated):
    """24 GHz, WR-42, square base: every assembly scheme builds feed and plate without errors (0.4.17 'max() … empty')."""
    from feedlab_core import geometry
    at = AppTest.from_file(str(ROOT / "feedlab_main.py"), default_timeout=600)
    at.run()
    _start(at)
    next(r for r in at.radio if r.label == "Base del feed").set_value("square").run()
    for scheme in ("feed_side", "guide_side", "plate_screwed"):
        # the radio of the latest run: an element kept from an older run carries that run's widgets, whose state
        # is gone after a scheme change (since 9/12 the square base opens on «plate_screwed»)
        at.radio(key="mount_scheme_square").set_value(scheme).run()
        assert not at.exception, _errors(at)
        assert not [e.value for e in at.error]
        assert at.session_state["mount_cfg"]["wg"] == "WR-42"
    # metric by default at 24 GHz (square flange, Ivan 1.0.4); «Pollici» really switches to UNC screws
    assert at.session_state["mount_sys"] == "metric" and at.session_state["mount_cfg"]["system"] == "metric"
    assert at.session_state["mount_cfg"]["plate_tap"] and at.session_state["mount_cfg"]["plate_screw"] == "M2.5"
    at.radio(key="mount_sys").set_value("imperial").run()
    assert not at.exception, _errors(at)
    assert at.session_state["mount_cfg"]["system"] == "imperial" and at.session_state["mount_cfg"]["plate_screw"] == "M2.5"   # metric name, converted to UNC in mount()
    at.radio(key="mount_sys").set_value("metric").run()
    assert not at.exception, _errors(at)
    assert at.session_state["mount_cfg"]["system"] == "metric" and at.session_state["mount_cfg"]["plate_screw"] == "M2.5"
    geometry.BASE.update({"shape": "round", "wg": None})
    geometry.MOUNT.clear()
    geometry.MOUNT.update({"wg": None})


def test_wall_and_base_apply_only_with_button(isolated):
    """Wall and base thickness behave like the other dimensions: nothing changes until "Applica modifiche"."""
    at = AppTest.from_file(str(ROOT / "feedlab_main.py"), default_timeout=600)
    at.run()
    _start(at)
    at.number_input(key="base_t_in").set_value(5.0).run()
    at.number_input(key="wall_in").set_value(1.5).run()
    assert ("base_t" not in at.session_state or at.session_state["base_t"] is None) and not at.session_state["wall"]
    next(b for b in at.button if b.label == "Applica modifiche").click().run()
    assert not at.exception, _errors(at)
    assert at.session_state["base_t"] == 5.0 and at.session_state["wall"] == 1.5


def test_illumination_changes_the_feed(isolated):
    """Changing the edge taper in the wizard rebuilds the feed at once (designed for the new f/D)."""
    at = AppTest.from_file(str(ROOT / "feedlab_main.py"), default_timeout=600)
    at.run()
    _start(at)
    fd_auto = at.session_state["fd_design"]
    next(r for r in at.radio if r.key == "ill_mode").set_value("taper").run()
    at.slider(key="ill_taper").set_value(16.0).run()
    assert not at.exception, _errors(at)
    fd16 = at.session_state["fd_design"]
    at.slider(key="ill_taper").set_value(8.0).run()
    fd8 = at.session_state["fd_design"]
    assert fd8 < fd_auto < fd16 or fd8 < fd16
    assert any("Progettato per f/D" in c.value for c in at.caption)


def test_lab_taper_slider_follows_and_drives_the_wizard(isolated):
    """The Laboratory has the same edge-taper slider as the wizard: moving it redesigns the feed at once."""
    at = AppTest.from_file(str(ROOT / "feedlab_main.py"), default_timeout=600)
    at.run()
    _start(at)
    fd0 = at.session_state["fd_design"]
    at.slider(key="lab_ill_taper").set_value(16.0).run()
    assert not at.exception, _errors(at)
    assert at.session_state["ill_mode"] == "taper" and at.session_state["ill_taper"] == 16.0
    assert at.slider(key="ill_taper").value == 16.0 and at.session_state["fd_design"] != fd0
    at.slider(key="ill_taper").set_value(9.0).run()
    assert at.slider(key="lab_ill_taper").value == 9.0


@pytest.mark.parametrize("band,square", [("24.048", True), ("47.088", False)])
def test_base_default_square_at_24_ghz(isolated, band, square):
    """Feed base: just "Circolare" / "Quadrata"; square by default with the square flange (24 GHz), round from 47."""
    from feedlab_core import geometry
    at = AppTest.from_file(str(ROOT / "feedlab_main.py"), default_timeout=600)
    at.run()
    _start(at, band)
    assert not at.exception, _errors(at)
    assert geometry.BASE["shape"] == ("square" if square else "round")
    radios = [r for r in at.radio if r.label == "Base del feed"]
    assert bool(radios) == square
    if radios:
        assert list(radios[0].options) == ["Circolare", "Quadrata"]
    geometry.BASE.update({"shape": "round", "wg": None})


def test_openems_invitation_after_some_changes(isolated):
    """Every 5 changes of the feed GEOMETRY the user is invited to validate it with openEMS; material, screws and
    other settings the simulations do not see never count (Ivan, 2026-12-04)."""
    at = AppTest.from_file(str(ROOT / "feedlab_main.py"), default_timeout=600)
    at.run()
    _start(at)
    shown = []
    for m in ["Ottone argentato", "Ottone CuZn39Pb3"] * 3:
        at.selectbox(key="material_sel").select(m).run()
        shown += [t.value for t in at.toast]
    assert not any("openEMS" in t for t in shown)
    for w in [1.5, 2.5] * 3:
        at.session_state["wall"] = w
        at.run()
        shown += [t.value for t in at.toast]
    assert any("openEMS" in t for t in shown)


def test_measurements_tab_overlays_simulation(isolated):
    """Tab Misure vs simulazione: S11, pattern table and sun / cold sky Y laid over the simulation, saved in the
    project state."""
    import numpy as np
    at = AppTest.from_file(str(ROOT / "feedlab_main.py"), default_timeout=600)
    at.run()
    _start(at)
    f = np.linspace(23.0, 25.0, 81)
    th = np.arange(-90, 91, 5)
    at.session_state["measurements"] = {"s11": {"source": "t", "name": "feed.s1p", "f_ghz": f.tolist(),
                                                "s11_db": np.minimum(-25 + 15 * ((f - 24.1) / 0.6) ** 2, -2).tolist()}}
    at.session_state["meas_pat_text"] = "\n".join(f"{t}; {-12 * (t / 50) ** 2:.1f}; {-12 * (t / 48) ** 2:.1f}" for t in th)
    at.session_state["meas_y_cold"] = 3.5
    at.session_state["meas_y_sun"] = 12.0
    at.session_state["meas_flux"] = 600.0
    at.run()
    assert not at.exception, _errors(at)
    summ = at.session_state["measurements"]["summary"]
    assert set(summ) == {"s11", "pattern", "noise"}
    assert {"E", "H", "amplitude_eff_meas"} <= set(summ["pattern"])
    assert summ["noise"]["t_ant_meas"] > 0 and summ["noise"]["eta_meas"] > 0
    assert at.session_state["measurements"]["noise"]["y_sun"] == 12.0


@pytest.mark.parametrize("lang", ["it", "en"])
def test_simple_horns_not_in_feed_list(isolated, monkeypatch, lang):
    """1.0.3: conical, rectangular and diagonal horns are no longer offered in the feed type list."""
    monkeypatch.setenv("FEEDLAB_LANG", lang)
    at = AppTest.from_file(str(ROOT / "feedlab_main.py"), default_timeout=600)
    at.run()
    k = next(s for s in at.selectbox if s.label in ("Tipo di feed", "Feed type"))
    assert len(k.options) == 11, k.options      # 10 designed feeds + «Feed importato da file STEP» (last)
    assert k.options[-1] in ("Feed importato da file STEP", "Feed imported from a STEP file"), k.options
    assert not [o for o in k.options if re.search(r"\bhorn\b|tromba", o, re.I)], k.options
    assert not at.exception, _errors(at)


def _project_file(f, kind, dish, material, wg, plate_rf, wall=None, over=None):
    from feedlab_core import geometry, project
    S = {"f_ghz": f, "dish": dish, "feed_kind": kind, "material": material, "overrides": {kind: dict(over or {})},
         "wr_wg": wg, "plate_rf": plate_rf, "wall": wall, "fd_design": None}
    geo = geometry.build(kind, f, fD=dish.fD, wall=wall, **dict(over or {}))
    return project.to_json(project.build(S, geo, dish.fD)).encode()


def _open(at, monkeypatch, data):
    """Open a project file like the user (📂 Apri in FeedLab), with the public repository replaced by `data`."""
    from feedlab import public_projects
    monkeypatch.setattr(public_projects, "download", lambda path, *a, **k: data)
    monkeypatch.setattr(public_projects, "list_projects",
                        lambda *a, **k: [{"path": "projects/x.feedlab.json", "name": "x", "folder": ""}])
    at.button(key="pub_list_btn").click().run()
    at.button(key="pub_open").click().run()
    assert not at.exception, _errors(at)
    assert any("Progetto aperto" in s.value for s in at.success)


def test_second_project_does_not_keep_data_of_the_first(isolated, monkeypatch):
    """Opening a project after another one (or after working on a design) starts from a clean session: dish,
    dimensions, wall, base, plate and fields come from the new file only, never from the design open before."""
    from feedlab_core import wizard
    at = AppTest.from_file(str(ROOT / "feedlab_main.py"), default_timeout=600)
    at.run()
    _start(at, feed="iz0jny")                          # catalogue dish chosen in the wizard, 24 GHz
    at.number_input(key="in_iz0jny_input_length").set_value(10.0).run()
    at.number_input(key="wall_in").set_value(1.5).run()
    at.number_input(key="base_t_in").set_value(5.0).run()
    next(b for b in at.button if b.label == "Applica modifiche").click().run()
    at.radio(key="plate_w_pol").set_value("Orizzontale").run()
    assert at.session_state["wall"] == 1.5 and at.session_state["plate_rf"][0] == "H"

    big = wizard.dish_from_prime(1200, 0.38)
    _open(at, monkeypatch, _project_file(47.088, "skobelev", big, "Alluminio 6082/6061 T6", "WR-22", ("V", 4.7, 0.0, True)))
    ss = at.session_state
    assert ss["f_ghz"] == 47.088 and ss["feed_kind"] == "skobelev" and ss["material"] == "Alluminio 6082/6061 T6"
    assert ss["dish"].D_mm == 1200 and abs(ss["dish"].fD - 0.38) < 1e-9     # not the dish left in the wizard
    assert not ss["wall"] and ("base_t" not in ss or ss["base_t"] is None) and ss["overrides"] == {"skobelev": {}}
    assert ss["plate_rf"][0] == "V" and ss["plate_w_pol"] == "Verticale"
    assert ss["wall_in"] != 1.5 and "in_iz0jny_input_length" not in ss

    # back to an iz0jny project: its own dimensions, not the 10 mm typed on the first design
    dish = at.session_state["dish"]
    _open(at, monkeypatch, _project_file(24.048, "iz0jny", wizard.dish_from_prime(900, 0.45), "Ottone CuZn39Pb3", "WR-42",
                                         ("H", 9.48, 0.0, True), wall=1.2))
    ss = at.session_state
    assert ss["dish"].D_mm == 900 and ss["dish"] is not dish
    assert ss["wall"] == 1.2 and ss["overrides"] == {"iz0jny": {}} and ss["plate_w_pol"] == "Orizzontale"
    assert at.number_input(key="in_iz0jny_input_length").value != 10.0


def test_project_outputs_saved_to_output_folder(isolated, monkeypatch):
    """📦 Project outputs: «Genera» also writes the files in <output folder>/<file name>/ and shows the path."""
    out = isolated / "inst" / "output"
    monkeypatch.setenv("FEEDLAB_OUTPUT", str(out))
    at = AppTest.from_file(str(ROOT / "feedlab_main.py"), default_timeout=600)
    at.run()
    _start(at)
    at.checkbox(key="out_full").uncheck().run()          # only the project file: fast
    assert at.checkbox(key="out_save").value is True
    next(b for b in at.button if b.label == "⚙️ Genera").click().run()
    assert not at.exception, _errors(at)
    saved = [p for p in out.rglob("*") if p.is_file()]
    assert [p.name for p in saved] == ["mm-FeedLab_w2imu_24.048GHz.feedlab.json"]
    assert saved[0].parent == out / "mm-FeedLab_w2imu_24.048GHz"
    assert any(str(saved[0].parent) in i.value and "1 file salvato in" in i.value for i in at.info)
    assert any(b.label == "📂 Apri la cartella" for b in at.button)
    # the saved project now appears in the list of «Open a project file» and opens from there
    at.run()
    assert at.selectbox(key="proj_recent").value == 0
    next(b for b in at.button if b.key == "proj_open_recent").click().run()
    assert not at.exception, _errors(at)
    assert any("Progetto aperto." in s.value for s in at.success)


def test_band_change_after_opening_a_project_redesigns_the_feed(isolated, monkeypatch):
    """A 24 GHz project opened: 47 GHz is refused until «Riparti dalla procedura guidata» (Ivan, 2026-12-05), then
    the 24 GHz dimensions must not stay with the new frequency
    (Ivan: you could not tell whether the dimensions came from the project or from the band). The sidebar says
    where the dimensions come from, and after the band change that they were recomputed."""
    from feedlab_core import geometry, wizard
    at = AppTest.from_file(str(ROOT / "feedlab_main.py"), default_timeout=600)
    at.run()
    _start(at)
    over = {"pitch": 3.9}
    _open(at, monkeypatch, _project_file(24.048, "axial_corrugated", wizard.dish_from_prime(1200, 0.45),
                                         "Alluminio 6082/6061 T6", "WR-42", ("V", 9.48, 0.0, True), wall=3.0, over=over))
    assert at.session_state["overrides"] == {"axial_corrugated": over}
    assert any("Quote dal progetto aperto" in i.value and "24.048 GHz" in i.value for i in at.info)
    b = at.selectbox(key="band_sel")
    b.select(next(o for o in b.options if o.startswith("47.088"))).run()
    assert not at.exception, _errors(at)
    assert at.session_state["f_ghz"] == 24.048    # the project keeps its band (Ivan, 2026-12-05)
    assert any("Cambio banda non ammesso" in w.value for w in at.warning)
    next(b_ for b_ in at.button if b_.label == "🧭 Riparti dalla procedura guidata").click().run()
    b = at.selectbox(key="band_sel")
    b.select(next(o for o in b.options if o.startswith("47.088"))).run()
    assert not at.exception, _errors(at)
    ss = at.session_state
    assert ss["f_ghz"] == 47.088 and ss["overrides"] == {} and not ss["wall"]
    assert not any("Quote dal progetto aperto" in i.value for i in at.info)
    assert any("quote ricalcolate per 47.088 GHz" in w.value for w in at.warning)
    next(s for s in at.selectbox if s.label == "Tipo di feed").select("axial_corrugated").run()
    old = geometry.build("axial_corrugated", 24.048, fD=0.45, wall=3.0, **over)
    txt = " ".join(m.value for m in at.markdown)
    assert "Lunghezza totale" in txt and f"{old.length:.2f} mm" not in txt   # not the 24 GHz feed any more


def test_10ghz_project_opens(isolated, monkeypatch):
    """The 10 GHz band stays in mm-FeedLab (Ivan, 2026-12-05): a 10 GHz project of FeedLab opens normally."""
    from feedlab import public_projects
    from feedlab_core import wizard
    at = AppTest.from_file(str(ROOT / "feedlab_main.py"), default_timeout=600)
    at.run()
    _start(at)
    data = _project_file(10.368, "skobelev", wizard.dish_from_prime(1200, 0.38), "Alluminio 6082/6061 T6", "WR-90",
                         ("V", 21.0, 1.5, True))
    monkeypatch.setattr(public_projects, "download", lambda path, *a, **k: data)
    monkeypatch.setattr(public_projects, "list_projects",
                        lambda *a, **k: [{"path": "projects/x.feedlab.json", "name": "x", "folder": ""}])
    at.button(key="pub_list_btn").click().run()
    at.button(key="pub_open").click().run()
    assert not at.exception, _errors(at)
    assert not at.error, [e.value for e in at.error]
    assert at.session_state["f_ghz"] == 10.368 and at.session_state["feed_kind"] == "skobelev"
    assert at.session_state["band_sel"] == "10.368 GHz (3 cm)"


def test_project_out_of_range_is_not_opened(isolated, monkeypatch):
    """A project below the mm-FeedLab bands (here 5.76 GHz) is refused with a clear message (FeedLab cm covers
    1.3 to 10 GHz) and the design on screen stays as it was."""
    from feedlab import public_projects
    from feedlab_core import wizard
    at = AppTest.from_file(str(ROOT / "feedlab_main.py"), default_timeout=600)
    at.run()
    _start(at)
    data = _project_file(5.76, "skobelev", wizard.dish_from_prime(1200, 0.38), "Alluminio 6082/6061 T6", "WR-159",
                         ("V", 21.0, 1.5, True))
    monkeypatch.setattr(public_projects, "download", lambda path, *a, **k: data)
    monkeypatch.setattr(public_projects, "list_projects",
                        lambda *a, **k: [{"path": "projects/x.feedlab.json", "name": "x", "folder": ""}])
    at.button(key="pub_list_btn").click().run()
    at.button(key="pub_open").click().run()
    assert not at.exception, _errors(at)
    assert any("5.76 GHz" in e.value and "cm-FeedLab" in e.value for e in at.error), [e.value for e in at.error]
    assert at.session_state["f_ghz"] == 24.048 and at.session_state["feed_kind"] == "w2imu"


def test_band_menu_in_frequency_order(isolated):
    """mm-FeedLab: all bands in frequency order, «10.368 GHz (3 cm)» first, always selectable (Ivan 2026-12-05)."""
    at = AppTest.from_file(str(ROOT / "feedlab_main.py"), default_timeout=600)
    at.run()
    b = next(s for s in at.selectbox if s.label == "Banda")
    assert [o.split(" GHz")[0] for o in b.options[:-1]] == ["10.368", "24.048", "47.088", "76.032", "122.25",
                                                             "134.928", "241.92"]
    assert b.options[0] == "10.368 GHz (3 cm)"
    assert not at.exception, _errors(at)


def test_first_start_asks_name_and_callsign(isolated, monkeypatch):
    """First start: the window «👤 Nome e nominativo»; saved, it is not asked again and the sidebar shows it."""
    from feedlab_core import author
    at = AppTest.from_file(str(ROOT / "feedlab_main.py"), default_timeout=600)
    at.run()
    assert not at.exception, _errors(at)
    at.text_input(key="_author_name").set_value("Mario Rossi")
    at.text_input(key="_author_call").set_value("iz0abc")
    at.button(key="_author_save").click().run()
    assert not at.exception, _errors(at)
    assert author.designed_by() == "Mario Rossi IZ0ABC"
    assert any("Progettato da: Mario Rossi IZ0ABC" in c.value for c in at.caption)
    at2 = AppTest.from_file(str(ROOT / "feedlab_main.py"), default_timeout=600)
    at2.run()
    assert not [t for t in at2.text_input if t.key == "_author_name"]     # not asked again


def test_open_example_from_the_repository(isolated, monkeypatch):
    """«📘 Apri esempio»: the 241 GHz example of esempi/ (served from the local folder) opens with its designer."""
    from feedlab_core import examples
    ex_dir = ROOT / "esempi"
    monkeypatch.setenv("FEEDLAB_NO_AUTHOR_PROMPT", "1")
    monkeypatch.setattr(examples, "_get", lambda url, timeout: (ex_dir / url.rsplit("/esempi/", 1)[1]).read_bytes())
    at = AppTest.from_file(str(ROOT / "feedlab_main.py"), default_timeout=600)
    at.run()
    at.button(key="_ex_btn").click().run()
    assert not at.exception, _errors(at)
    pick = at.radio(key="_ex_pick")
    assert len(pick.options) == 7 and "241" in pick.options[-1], pick.options   # one per band, by frequency
    pick.set_value(6).run()
    at.button(key="_ex_open").click().run()
    assert not at.exception, _errors(at)
    assert abs(at.session_state["f_ghz"] - 241.92) < 1e-6 and at.session_state["feed_kind"] == "w2imu"
    assert any("Progetto di Ivan IZ0JNY" in c.value for c in at.caption)


def test_step_feed_at_47_ghz_after_an_example(isolated, monkeypatch, tmp_path):
    """FeedLab PRO 0.9.8: open the 47 GHz example, switch to «Feed importato da file STEP» and import a horn
    (input Ø 5.083 mm, mouth 30.2 mm): the WR-22 plate takes the imported Ø, the assembly says the imported base is
    not drilled, the cost estimate works (it read gfeed.mount, which an imported feed has not) and nothing fails."""
    import feedlab
    import numpy as np
    from feedlab_core import cad, examples, geometry, step_import
    monkeypatch.setattr(feedlab, "EDITION", "PRO")
    monkeypatch.setenv("FEEDLAB_NO_AUTHOR_PROMPT", "1")
    monkeypatch.setattr(examples, "_get", lambda url, timeout: (ROOT / "esempi" / url.rsplit("/esempi/", 1)[1]).read_bytes())
    ri, ra = 5.083 / 2, 30.2 / 2
    prof = [(0.0, ri), (10.0, ri)] + [(10.0 + 45.0 * u, ri + (ra - ri) * (0.6 * u + 0.4 * np.sin(np.pi * u / 2) ** 2))
                                      for u in np.linspace(0, 1, 41)[1:]]
    g = geometry._finish("eme_profiled", 47.088, {"Di_input": 2 * ri, "D_aperture": 2 * ra, "wall": 2.0}, prof, 2.0,
                         flange=False, notes=[])
    stp = cad.export_step(g, tmp_path / "horn47.step")
    at = AppTest.from_file(str(ROOT / "feedlab_main.py"), default_timeout=900)
    at.run()
    at.button(key="_ex_btn").click().run()
    pick = at.radio(key="_ex_pick")
    pick.set_value(next(i for i, o in enumerate(pick.options) if "47.088" in o)).run()
    at.button(key="_ex_open").click().run()
    assert at.session_state["feed_kind"] == "chaparral", _errors(at)
    next(s for s in at.selectbox if s.label == "Tipo di feed").set_value("step_import").run()
    assert at.session_state["feed_kind"] == "step_import"
    sha = step_import.register(stp.read_bytes(), "horn47.step")
    ov = dict(at.session_state["overrides"])
    ov["step_import"] = {"step": sha}
    at.session_state["overrides"] = ov
    at.run()
    assert not at.exception, _errors(at)
    assert not at.error, [e.value for e in at.error]
    assert abs(at.session_state["plate_w_dcirc"] - 5.083) < 1e-3
    caps = [c.value for c in at.caption]
    assert any("Feed importato da file STEP: la base del feed resta quella del file" in c for c in caps)
    assert not [c for c in caps if "Stima non disponibile" in c], caps
    assert any("UG-383/U" in m.value for m in at.markdown) or any("UG-383/U" in c for c in caps)


def test_pro_edition_has_palace_tab(isolated, monkeypatch):
    """mm-FeedLab PRO (test build, feedlab/EDITION): tab «Simulazione full-wave» with the choice T-Solver openEMS /
    F-Solver Palace (FeedLab-core); with Palace the tabs are those of Palace. The normal build has no choice."""
    import feedlab
    monkeypatch.setattr(feedlab, "EDITION", "PRO")
    at = _start(AppTest.from_file(str(ROOT / "feedlab_main.py"), default_timeout=600).run())
    assert not at.exception, _errors(at)
    r = at.radio(key="fw_solver")
    assert r.value == "openems"
    r.set_value("palace").run()
    assert not at.exception, _errors(at)
    assert any("F-Solver" in e.label for e in at.expander)
    monkeypatch.setattr(feedlab, "EDITION", "")
    at = _start(AppTest.from_file(str(ROOT / "feedlab_main.py"), default_timeout=600).run())
    assert not [w for w in at.radio if w.key == "fw_solver"]
