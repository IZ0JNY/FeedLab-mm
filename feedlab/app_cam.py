# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Ivan De Cesaris, IZ0JNY
"""«Lavorazione CNC» box of the Project outputs tab: DXF, reference G-code and machining advice (feedlab.cam)."""
from __future__ import annotations

from feedlab import cam, filenames as _filenames, geometry
from feedlab.cam import _L


def render(st, S, plv, gfeed, work) -> None:
    f_ = S.f_ghz
    material = S.material
    fbase = f"{gfeed.kind}_{f_:g}GHz".replace(".", "p")
    pbase = f"plate_{plv.wg}_{f_:g}GHz_{plv.polarization}".replace(".", "p")
    fname = _filenames.clean(S.get(f"fname_feed_{fbase}"), fbase)
    pname = _filenames.clean(S.get(f"fname_plate_{pbase}"), pbase)
    title = geometry.short_title(geometry.FEED_TYPES.get(gfeed.kind, gfeed.kind), f_)
    lathe_ok = hasattr(gfeed, "polygons") and bool(getattr(gfeed, "polygons", None))
    with st.container(border=True):
        st.subheader(_L("🏭 Lavorazione CNC: DXF, G-code e consigli", "🏭 CNC machining: DXF, G-code and advice"))
        st.caption(_L("Profilo del feed per il tornio e vista della piastrina per la fresa (DXF, in mm), programmi "
                      "G-code ISO/Fanuc di riferimento e una scheda con utensili e tolleranze per questa banda. "
                      "Il G-code è un punto di partenza: verificalo sempre nel simulatore della macchina.",
                      "Feed profile for the lathe and plate view for the mill (DXF, in mm), reference ISO/Fanuc "
                      "G-code programs and a sheet with tools and tolerances for this band. The G-code is a starting "
                      "point: always check it in the machine's simulator."))
        if not lathe_ok:
            st.info(_L("Tromba rettangolare: non si tornisce. Per il feed usa lo STEP (fresatura 3D o elettroerosione); "
                       "qui ci sono i file della piastrina.",
                       "Rectangular horn: it is not turned. For the feed use the STEP (3D milling or EDM); the plate "
                       "files are here."))
        if cam.cut_class(material) is None:
            st.warning(_L("Materiale stampato in 3D: i programmi G-code non servono, restano DXF e consigli.",
                          "3D-printed material: no G-code programs, only the DXF and the advice."))
        c1, c2 = st.columns(2)
        lrpm = c1.number_input(_L("Giri massimi del tornio (giri/min)", "Lathe maximum speed (rpm)"), 500, 60000,
                               4000, 500, key="cam_lathe_rpm")
        mrpm = c2.number_input(_L("Giri massimi della fresa (giri/min)", "Mill maximum speed (rpm)"), 1000, 80000,
                               12000, 1000, key="cam_mill_rpm")
        with st.expander(_L(f"Consigli per {f_:g} GHz e {material}", f"Advice for {f_:g} GHz and {material}"),
                         expanded=True):
            for a in cam.advice(gfeed if lathe_ok else None, plv, material, f_):
                st.markdown(f"**{a.title}**\n" + "\n".join(f"- {x}" for x in a.lines))
        sig = (fname, pname, f_, material, gfeed.kind, int(lrpm), int(mrpm), repr(gfeed.params), plv.a, plv.b,
               plv.body_t, plv.outer)
        if st.button(_L("🏭 Genera i file CNC", "🏭 Generate the CNC files"), key="cam_make"):
            with st.spinner("DXF / G-code…"):
                files = cam.package(gfeed if lathe_ok else None, plv, material, f_, fname, pname, title,
                                    int(lrpm), int(mrpm))
                if cam.cut_class(material) is None:
                    files = {k: v for k, v in files.items() if not k.endswith(".nc")}
                S["cam_files"] = (sig, files)
        got = S.get("cam_files")
        if got and got[0] == sig:
            from feedlab import report as _report
            files = got[1]
            st.download_button(_L("⬇️ Scarica i file CNC (ZIP)", "⬇️ Download the CNC files (ZIP)"),
                               _report.zip_all(files), file_name=f"{fname}_cnc.zip", mime="application/zip",
                               key="cam_zip")
            cols = st.columns(min(len(files), 5))
            for i, (n, b) in enumerate(files.items()):
                cols[i % len(cols)].download_button(f"⬇️ {n}", b, file_name=n, key=f"cam_dl_{n}",
                                                    mime="text/plain" if n.endswith((".nc", ".txt")) else
                                                    "application/dxf")
