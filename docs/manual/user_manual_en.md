# mm-FeedLab — User Manual

**Feed / illuminator design laboratory for millimetre-wave bands, 24–241 GHz (plus 10 GHz)**
Version {VERSION} · Software designed by Ivan De Cesaris, IZ0JNY

## 1. Welcome to mm-FeedLab

mm-FeedLab designs **dish feeds** (the illuminator at the focus of the reflector) for the amateur **millimetre-wave** bands, from **24 to 241 GHz**, and produces everything the workshop needs to build them. It is meant for EME, tropo and satellite operators: from choosing the right feed for *your* dish to the dimensioned drawing, the STEP file, the programs for the lathe and the mill and a check with a full-wave simulator. **10.368 GHz** remains selectable at the bottom of the band list, with every function, even though it is not a millimetre-wave band.

mm-FeedLab was born from **FeedLab 1.1.0** and uses the same calculation engine (**FeedLab-core**), shared with FeedLab and with **cm-FeedLab** (the centimetre bands). Compared with FeedLab it adds what is needed above 24 GHz: the 241 GHz band with the WR-4 and WR-3 waveguides, the plate optimised together with the feed, the stepped transformer, tolerances in micrometres, flange misalignment, real losses with roughness and plating, and the files for CNC machines.

The program grew from a simple idea: numerical simulation of feeds should not be a privilege of those who own expensive licences. mm-FeedLab brings together the published design rules (W1GHZ, OE2IGL, Skobelev, IZ0JNY…), a fast mode-matching solver that answers in a few seconds and, when needed, openEMS, a free FDTD simulator that mm-FeedLab installs and drives by itself.

### 1.1 What mm-FeedLab does

- **Chooses the feed** that best suits your dish (commercial catalogue of 36 models, or a dish you measured yourself), your goal (gain in TX, G/T in RX, EME) and your means (lathe/CNC or sheet metal only).
- **Designs the feed for the illumination you choose** (edge taper in dB) and computes every inner dimension from the published rules; every dimension stays editable.
- **Simulates the feed in a few seconds** with mode matching: S11 over the band, aperture modes, E- and H-plane patterns with the −10 dB angle, phase centre, efficiency on the dish, gain, system temperature and G/T.
- Computes the **dish + feed system with real losses**: roughness and plating of the inside, guide to the preamplifier, feed or subreflector blockage, dish surface, mismatch, up to the **G/T** (prime focus, offset and Cassegrain).
- Lets you **try variants** and see at once whether the signal-to-noise ratio gets better or worse (**Laboratory**), with sensitivity, **automatic optimisation**, **fabrication tolerance analysis** (Monte Carlo) and robust optimisation; at **122, 134 and 241 GHz** also the **Monte Carlo in micrometres of feed + plate + flange** and the return loss of **flange misalignment**.
- Designs the **plate** from the feed's circular waveguide to the rectangular WR waveguide, **optimised together with the feed** as a single system (total S11), with **1, 2 or 3 steps**, and decides **how feed and plate are fixed** to the external waveguide: holes, threads, counterbores, screws, alignment pins.
- Produces the **dimensioned PDF drawing** (with tolerances), the **STEP** file for CAD/CAM and the **STL** for 3D printing, for feed and plate, and the **files for the CNC workshop**: **DXF** for lathe and mill, reference **G-code** and the band's **tools and tolerances sheet**.
- Exports **ready-to-run openEMS scripts and a CST Studio Suite macro**, for those who want to simulate elsewhere.
- Installs and drives **openEMS** for a **full-wave check** (single simulation, mesh convergence, parameter sweep, plate optimised with the feed, space mapping), always at **100 cells/λ**.
- Generates the **project documents** (full report, simulations, dish, plate, assembly, table of all data) and a **project file** `.feedlab.json` to share and reopen.
- **Compares your measurements** (S11, radiation pattern, Sun noise and cold sky) with the simulation and tells you whether the agreement is good, fair or poor, with the likely causes.

### 1.2 What mm-FeedLab does not do

- **It does not replace measurements**: results are *design estimates*. On real dishes the efficiency is usually 12–15 points below the computed value (W1GHZ, WD5AGO), and at millimetre waves surface accuracy and pointing matter even more.
- **It does not cover the centimetre bands** below 10 GHz (for example septum feeds for 1296 MHz): that is what **cm-FeedLab** is for.
- The fast solver does not see everything: the WR transition, screws, fillets and machining defects are left out. For a new or heavily modified design the confirmation is openEMS.
- The **G-code** is a **reference** program: always check it in your machine's simulator before cutting the part (§17.6).

> **Rule of thumb.** Use the fast solver to *choose and fine-tune*, openEMS to *confirm* a new or heavily modified design and to *optimise the plate together with the feed*, and a return-loss or Sun-noise measurement to *verify* the real part. mm-FeedLab walks you through all three steps.

### 1.3 The workflow in ten steps

| # | Where | What you do |
|---|---|---|
| 1 | Sidebar | choose band, material, WR waveguide and base shape; from here on the band stays fixed for the whole project (§6.5) |
| 2 | 🧭 Guided procedure | choose the dish, the goal and the illumination; mm-FeedLab ranks the suitable feeds |
| 3 | 📐 Feed design | check and touch up the dimensions; wall and base thickness; CNC outer profile |
| 4 | 🎛️ Laboratory | try variants, optimise, analyse tolerances (at 122/134/241 GHz also feed + plate + flange in µm) |
| 5 | 📈 Simulation & S11 · 🌐 3D pattern · 🧊 3D model | look at S11, patterns, efficiency, the dish + feed system with real losses, the G/T and the part in 3D |
| 6 | 🔩 Assembly | decide how everything is fixed to the external waveguide |
| 7 | 🔲 WR plate | design the plate (1, 2 or 3 steps), optimise it together with the feed and download drawing and STEP |
| 8 | 📄 Drawing & STEP | download PDF, STEP, STL and the scripts for the simulators |
| 9 | 🖥️ Full-wave openEMS | optional, but recommended: confirm the design and optimise the plate together with the feed, at 100 cells/λ (§16.0, §16.3) |
| 10 | 📦 Project outputs · 🧪 Measurements vs simulation | check feasibility, generate documents and CNC files (DXF, G-code, tools sheet), save the project and, once the part is built, compare the measurements |

### 1.4 What's new in mm-FeedLab {VERSION}

mm-FeedLab {VERSION} adds:

| New | Where | Section |
|---|---|---|
| **Zoom in the 3D views**: **🔍+ / 🔍−** buttons in the bar of every 3D chart, the mouse wheel still scrolls the page; the plate in Assembly no longer stays empty | 🧊 3D model, 🌐 3D pattern, 🔩 Assembly, 🔲 WR plate | §13.3 |
| **Desktop shortcut icon**: shows the new icon after an update too | installation | §4 |
| **Credits**: Bill KB2SA; Rainer DF5MO's name shortened | ℹ️ Credits | §19 |

#### New in 0.9

| New | Where | Section |
|---|---|---|
| **New start-up window and new icon**: a copper 47 GHz corrugated feed at start-up; copper-coloured icon, distinct from cm-FeedLab's | program start | §4.1 |
| **Easier 3D views**: every 3D view rotates freely in every direction (past the poles too); the mouse wheel always scrolls the page and no longer zooms; zoom and pan with the buttons of the chart bar | 🧊 3D model, 🌐 3D pattern, 🔩 Assembly, 🔲 WR plate | §12 |
| **Custom dish in cm**: diameter, axes, depth and focal length are entered in centimetres (0.1 cm = 1 mm steps); the program still works in mm | 🧭 Guided procedure | §7.2 |
| **Dish of the open project**: after opening an example or a project, the guided procedure shows the dish in use «from the open project», like the sidebar | 🧭 Guided procedure | §7.3 |
| **openEMS at work**: while a simulation runs or waits in the queue the Band menu is locked; bar with **⏹️ Stop** (with confirmation) in ② and ③; openEMS' Python bindings are repaired by themselves after an update | 🖥️ Full-wave openEMS | §16.4 |
| **Number fields**: a half-typed number is no longer applied | every number field | §5.4 |
| **Credits**: Zdenek OK1DFC for the feed mechanics | ℹ️ Credits | §19 |

#### New in 0.7

| New | Where | Section |
|---|---|---|
| **🖨️ LNB holder ring**: a 3D-printed ring that opens (two halves with screws) and closes around the neck of the feed, so the feed is clamped in the dish's LNB holder like an ordinary LNB; you set the outer diameter and the height and download STEP and STL; it also explains which material to use (PETG recommended). Round feeds at 10 and 24 GHz only | 🖨️ LNB holder ring | §13.7 |

#### New in 0.6

| New | Where | Section |
|---|---|---|
| **Complete export for CST and FEKO**: CST macro with the WR waveguide and flange, λ/4 plate, feed and TE10 port at the bottom; in the ZIP the assembly in one STEP file, one STL file per part (for FEKO) and the port coordinates; the dish is added only if you choose it | 📄 Drawing & STEP | §15.2 |
| **Queue of openEMS simulations**: queue several variants with **➕ Add to queue**, start them now or at a chosen time (at night, for example), they run one after the other and at the end **📊 Compare the results** sets them side by side | 🖥️ Full-wave openEMS | §16.3, §16.4 |
| **Name and callsign** asked at the first start and printed under **Designed by** on drawings, reports, DXF and project files | sidebar | §4.7 |
| **📘 Open example**: one example feed for each band, downloaded from the GitHub repository | sidebar | §4.8 |
| **Number fields without Enter**: the number you type is taken after a moment; out of range, the field uses the nearest limit and a red line gives the minimum and maximum | every tab | §5.4 |
| **Tutorial: ordering from JLCCNC** the 24 GHz feed and its plate, with an economical order (6061 aluminium, standard tolerances, threads, as-machined finish) | — | §29 |
| **24 GHz tutorial** with the openEMS result screenshots redone with mm-FeedLab | — | §26 |
| **Credits**: Rainer DF5MO, for testing the CST/FEKO export and the plate | ℹ️ Credits | §19 |

#### New in 0.5

| New | Where | Section |
|---|---|---|
| **Plate corrected from the measured S11**: from the Touchstone measurement (.s1p with phase) of the feed with the plate mounted, the new aperture and thickness that cancel S11 at f0 | 🔲 WR plate | §14.2 |
| **📖 Glossary** with figures in the Simulation & S11 tab and a theory refresher in the manual | 📈 Simulation & S11 | §2.10 |
| **💙 Support mm-FeedLab** with PayPal.me buttons | ℹ️ Credits | §19.1 |
| **New-version notice** also for cm-FeedLab | sidebar | §4.5 |

#### New in 0.4, the first version

Version 0.4 has every function of FeedLab 1.1.0 and in addition:

| New | Where | Section |
|---|---|---|
| **Millimetre-wave bands from 24 to 241 GHz** (24.048, 47.088, 76.032, 122.25, 134.928, 241.92 GHz) with the **IEEE Std 521-2019** designation; **10.368 GHz** at the top of the list as «10.368 GHz (3 cm)» | sidebar · ℹ️ Credits | §1.6, §6.1 |
| **241 GHz** with the **WR-4** and **WR-3** waveguides on a round **UG-387/U mod.** flange; for now only the **W2IMU** (three variants) and **Skobelev** feeds | sidebar · 🧭 Guided procedure | §6.1, §7.7 |
| **Band locked once the feed is chosen**: a band change is refused with a warning and the **🧭 Start again from the Guided procedure** button | sidebar | §6.5 |
| **Plate optimised together with the feed**: openEMS simulates WR waveguide + plate + feed as a single system and corrects the plate until the **total S11** is below −40 dB | 🔲 WR plate · 🖥️ Full-wave openEMS | §14.2, §16.3 |
| **1, 2 or 3-step transformer** in the plate, with a table of the steps, enlarged windows and a **3D view** of the steps; machined as one piece from both sides or as stacked plates | 🔲 WR plate | §14.3 |
| **Files for the CNC workshop**: feed profile for the lathe and plate for the mill as **DXF**, reference ISO/Fanuc **G-code**, **tools and tolerances sheet** for the band | 📦 Project outputs | §17.6 |
| **Millimetre-wave tolerances** (122/134/241 GHz): Monte Carlo in µm of feed + plate + flange and **misalignment return loss** for UG-387 / IEEE 1785.2 | 🎛️ Laboratory | §9.7 |
| **Dish + feed system with real losses**: roughness, two-layer plating, guide to the preamplifier, feed or subreflector blockage, Ruze, S11, **G/T**; prime focus, offset and Cassegrain | 📈 Simulation & S11 | §10.5 |
| **openEMS on the mm bands**: always 100 cells/λ in the air of the feed, coarser mesh only in solid metal; long runs resume where they stopped | 🖥️ Full-wave openEMS | §16.3 |
| **Recommended tolerance ±0.005 mm at 241 GHz**, smallest cutter per band, starting zenith attenuation 2 dB above 200 GHz | various | §22.2, §22.5 |
| **New icon** of mm-FeedLab (the dish with the feed and the «mm» badge) and a program separate from FeedLab: it installs **next to it**, with its own folder, settings and Start menu entries | Windows · Linux | §4 |
| **Centring step** on the waveguide side of the plate, from 47 GHz, in the contact boss of the round flange, with adjustable height | 🔲 WR plate | §14.4 |
| **Scan of the real dish** (every band): import the point cloud of your dish, see the surface error in colour 3D, the real focus and the Ruze loss | 📈 Simulation & S11 | §10.6 |
| **Feed imported from a STEP file**: a feed drawn in a CAD program is analysed like the others (S11, patterns, dish + feed system, openEMS); the plate too can be imported from STEP for openEMS | 📐 Feed design · 🖥️ Full-wave openEMS | §8.4, §16.3 |
| **Step-by-step tutorials at 122 and 241 GHz**, from the guided procedure to the files for the CNC | — | §27, §28 |

### 1.5 Functions inherited from FeedLab

Everything FeedLab 1.1.0 could do is in mm-FeedLab, with the same tabs: dish catalogue, feed ranking, Laboratory, Assembly with the «ready for production» check, price estimate, openEMS, project comparison, measurements. The new features of each FeedLab version are described in the FeedLab manual; in this manual every function is explained as it is today in mm-FeedLab.

### 1.6 Bands and IEEE designation

mm-FeedLab works on the amateur bands below. Each band also has the name given by **IEEE Std 521-2019** (*Standard Letter Designations for Radar-Frequency Bands*). Above 110 GHz the standard uses no letters: 110 to 300 GHz is the «mm» band. 10 GHz stays selectable at the top of the list, but it is not a millimetre-wave band. The same table is in ℹ️ Credits.

| Band | Frequency | IEEE band | IEEE range | WR guides | Flange |
|---|---|---|---|---|---|
| 1.2 cm | 24.048 GHz | **K** | 18–27 GHz | WR-42 | square UG-595/U |
| 6 mm | 47.088 GHz | **V** | 40–75 GHz | WR-22, WR-19 | round UG-383/U (WR-19: mod.) |
| 4 mm | 76.032 GHz | **W** | 75–110 GHz | WR-12, WR-10 | round UG-387/U (WR-10: mod.) |
| 2.5 mm | 122.25 GHz | **mm** | 110–300 GHz | WR-8, WR-6 | round UG-387/U mod. |
| 2 mm | 134.928 GHz | **mm** | 110–300 GHz | WR-8, WR-6 | round UG-387/U mod. |
| 1.2 mm | 241.92 GHz | **mm** | 110–300 GHz | WR-4, WR-3 | round UG-387/U mod. |
| 3 cm (not mm-band) | 10.368 GHz | **X** | 8–12 GHz | WR-90, WR-75 | square |

## 2. Feed theory in brief

This chapter explains in a few pages what a feed (illuminator) has to do and how to read the numbers mm-FeedLab shows in every tab: f/D, edge taper, spillover, efficiency, phase centre, cross-pol, S11, G/T. Then it describes the feeds most often cited in the amateur literature and the ones mm-FeedLab can design. The curves are computed with the same models the app uses.

### 2.1 What a feed has to do

The feed sits at the focus of the dish and turns the wave coming from the waveguide into a spherical wave that illuminates the reflector (on receive it does the opposite). A good feed:

- **illuminates the whole dish** and sends little energy past the rim (spillover);
- has **a single phase centre**, i.e. the wave seems to start from one point, which goes at the focus;
- has **equal patterns in the E and H planes**, so the dish is illuminated symmetrically and cross-polarisation is low;
- is **matched** to the waveguide (low S11, at least −20 dB) and has **low ohmic loss**;
- **blocks little** in front of a prime-focus dish;
- for EME: **sees little of the warm ground** behind and around the dish, because every kelvin of noise counts.

There is no best feed overall: there is the right feed for a given dish (f/D, offset or prime focus), band and goal (maximum gain or maximum G/T).

### 2.2 f/D and opening angle

The **f/D** ratio (focal length divided by diameter) sets the angle at which the feed sees the rim of the dish. The half-angle is

**θ₀ = 2 · arctan( 1 / (4 · f/D) )**

![Left: three dishes with f/D 0.3, 0.45 and 0.7 and their opening angle; right: half-angle θ₀ and space attenuation at the rim against f/D]({IMG}/t01_geometry.jpg)

| f/D | θ₀ | Space attenuation at the rim | Kind of dish |
|---|---|---|---|
| 0.25 | 90.0° | 6.0 dB | deep, focus in the rim plane |
| 0.30 | 79.6° | 4.6 dB | deep prime focus |
| 0.35 | 71.1° | 3.6 dB | prime focus |
| 0.40 | 64.0° | 2.9 dB | classic EME prime focus |
| 0.45 | 58.1° | 2.3 dB | shallow prime focus |
| 0.50 | 53.1° | 1.9 dB | |
| 0.60 | 45.2° | 1.4 dB | offset (equivalent f/D) |
| 0.70 | 39.3° | 1.0 dB | offset |
| 0.80 | 34.7° | 0.8 dB | long offset |
| 1.00 | 28.1° | 0.5 dB | |

The rim of the dish is farther from the focus than the vertex: the signal reaches it weaker even with an isotropic feed. This is the **space attenuation**, 40·log₁₀(1/cos(θ₀/2)) dB. The **edge taper** mm-FeedLab shows is the sum of this and of the feed pattern level at θ₀.

An **offset** dish is a piece of a larger paraboloid: the feed sees it under a smaller angle and mm-FeedLab uses the **equivalent f/D** of that piece (§7.2). That is why feeds for offset dishes are narrower and longer than prime-focus ones.

The **OE2IGL** design guides (W2IMU and axial corrugated) start from the **full opening angle** 2·θ₀ instead of the f/D. For a prime-focus dish it is the same information: mm-FeedLab converts it by itself and writes the angle it used in the feed notes (f/D 0.6 gives 90.5°). With an offset dish the angle comes from the dish geometry (equivalent f/D), not from the "F/D" of TV dish datasheets, which uses another convention: in that case the notes remind you of it.

### 2.3 Efficiency and the spillover / illumination trade-off

The aperture efficiency η tells how much of the dish surface really works. mm-FeedLab splits it into factors that multiply:

| Factor | What it measures | How to improve it |
|---|---|---|
| **Spillover** (spillover efficiency η_spill) | fraction of the power radiated by the feed that the dish intercepts: η_spill = intercepted power / total power. The rest, the spillover, falls past the rim and is lost | narrower pattern or deeper dish |
| **Illumination** (taper efficiency) | how uniform the illumination is over the aperture; not to be confused with the *edge taper* (§2.2), the level at the rim relative to the centre in dB | wider pattern: rim lit almost like the centre |
| **Phase** | how much the reflected wave is in phase over the aperture | phase centre at the focus, spherical wavefront |
| **Polarisation (cross-pol)** | share of the power in the wanted polarisation | equal E and H patterns |
| **Blockage** | shadow of the feed and struts (prime focus) | small feed; zero on offset dishes |
| **Ohmic loss** | power lost in the metal | good conductor, smooth surfaces (§22.1) |

Spillover and illumination pull in opposite directions: a wide pattern lights the rim well but sends a lot past it, a narrow pattern wastes nothing outside but leaves the rim in the dark. The product has a flat maximum around **10–11 dB edge taper**, about **82 %** for an ideal cos^q feed.

![Spillover, illumination and their product against edge taper for an ideal cos^q feed on f/D 0.40. Yellow: 10–12 dB (maximum gain); grey: 12–16 dB (G/T, EME)]({IMG}/t02_efficiency.jpg)

For **receiving** (EME, radio astronomy) a somewhat stronger taper is chosen, **12–16 dB**: a few tenths of a dB of gain are lost but the feed sees much less warm ground past the rim, the antenna temperature drops and **G/T** rises. That is what the «G/T» goal of the wizard does (§7.4).

On real dishes a good feed reaches **70–80 %** after all factors; more than 85 % is an exceptional result. mm-FeedLab shows η and its factors in Simulation & S11 (§10) and checks them with openEMS (§16).

### 2.4 Phase centre

The **phase centre** is the point the feed's spherical wave seems to start from. It goes at the focus: with an error of a few tenths of λ along the axis the efficiency drops (phase error), with a sideways error the beam moves (squint). In feeds the phase centre is usually inside the feed, behind the aperture, and moves with frequency and a little between the E and H planes. mm-FeedLab computes it as the point that maximises efficiency and shows it in Simulation & S11 (§10) and in the openEMS results (§16).

### 2.5 E and H planes, modes and cross-polarisation

In a feed polarised along x the **E plane** contains the electric field (φ = 0°) and the **H plane** is perpendicular to it (φ = 90°). In an open circular waveguide the fundamental **TE11** mode has a field that is almost uniform along the E plane and goes to zero towards the walls along the H plane: that is why the E-plane pattern is narrower and has higher sidelobes.

![1.3 λ open circular waveguide: the E plane (solid grey) is much narrower than the H plane. Adding about 20 % of TM11 mode in phase (dual-mode feed) widens the E plane until it nearly matches the H plane, which does not change]({IMG}/t03_patterns.jpg)

If the two planes differ, the dish is illuminated elliptically and at φ = 45° a component in the wrong polarisation appears: the **cross-polarisation** (Ludwig 3), proportional to the difference between the E and H patterns. There are three classic ways of making the planes equal:

1. **Dual-mode (Potter)**: a step or a cone generates the **TM11** mode and a phasing cylinder brings it in phase with TE11 at the aperture. Narrow band (a few per cent) because the phase depends on length.
2. **Corrugations** (slots about λ/4 deep): they force the hybrid **HE11** mode, with nearly identical E/H patterns, very low cross-pol and wide bandwidth.
3. **Choke rings** (coaxial slots around the aperture): they stop the currents on the outer rim, widen the E plane and reduce back radiation. They suit the wide patterns of deep dishes.

### 2.6 Match, loss and noise

- **S11 / VSWR**: the power reflected back into the waveguide. −20 dB (VSWR 1.22) means 1 % reflected, 0.04 dB of loss: fine for every use. Steps and λ/4 plates are there to get it (§14).
- **Ohmic loss**: small (hundredths of a dB) with copper, silver-plated brass or aluminium at 10 GHz; it grows with frequency (skin depth δ) and with roughness. At millimetre waves it becomes tenths of a dB: §2.9.
- **Antenna temperature** and **G/T**: every tenth of a dB of loss before the LNA adds about 7 K; spillover onto the ground (about 290 K) adds noise in proportion. For EME, G/T matters more than gain.

### 2.7 Blockage

On a prime-focus dish the feed and its struts shadow the centre of the aperture. With a feed of diameter d on a dish D the loss is about (1 − (d/D)²)² and sidelobes rise too. On large dishes (D > 30 λ) it is almost negligible; on small dishes a narrow feed (open waveguide, VE4MA) is better than a wide corrugated one. On offset dishes there is no blockage.

### 2.8 The most cited feeds

| Feed | Principle | Typical f/D | Bandwidth | Construction |
|---|---|---|---|---|
| **Open circular waveguide (coffee-can)** | TE11 mode only | 0.25–0.4 | wide | tube |
| **W2IMU dual-mode** (Turrin, 1967) | TE11 + TM11 generated by a step, phasing cylinder | 0.5–0.95, offset | narrow (phasing) | lathe |
| **Pickett-Potter** (Potter 1963, Pickett 1984) | dual-mode with step, cone and cylinder | 0.5–0.95 | narrow (phasing) | lathe |
| **Dual-mode 'optimum' Skobelev** (Skobelev 2001, W1GHZ 2006 table) | dual-mode: 1.016 λ to 1.3 λ step and cone, optimised dimensions | > 0.9 | narrow (phasing) | lathe |
| **Dual-Flare** | step + cone + phasing cylinder + second cone | 0.6–0.9 | narrow (phasing) | lathe |
| **Chaparral** | circular waveguide + coaxial rings | < 0.4 | medium | lathe |
| **VE4MA / Super-VE4MA** | circular waveguide + choke (derived from the Kumar feed) | 0.35–0.45 | medium | lathe |
| **Corrugated (scalar, axial)** | hybrid HE11 mode forced by slots about λ/4 deep | 0.33–0.9 | wide | lathe |

The range of each feed is in §7.7; the ranking in §7.6 computes the efficiency of each feed on your dish. Some notes:

- **Open waveguide and coffee-can**: a tube of the right diameter, with or without a cup (coffee-can). The E and H planes are not equal (§2.5). Above about 0.95 λ diameter higher modes can propagate and distort the pattern (squint): mm-FeedLab warns about it.
- **W2IMU, Pickett-Potter, Skobelev and Dual-Flare**: smooth-wall dual-mode feeds. The dimensions (diameters, cone angle, phasing length) matter to a tenth of a millimetre on the high bands: the Lab shows which ones are critical (§9).
- **VE4MA and Chaparral**: feeds with choke rings around the aperture, for deep prime-focus dishes. mm-FeedLab's fast model does not describe them accurately (§10.4): for them openEMS (§16) and the repository projects (§17.4) are the reference.
- **Corrugated**: mm-FeedLab designs the axial-slot version (CT1DMK, OE2IGL calculation), turned from the front instead of with radial slots.

Further reading: Paul Wade W1GHZ's online «Microwave Antenna Book» (feed chapter), the articles by OE2IGL and VE4MA, and P.-S. Kildal, «Foundations of Antenna Engineering». The authors of each feed are also listed in ℹ️ Credits (§19).

### 2.9 Millimetre waves: what changes

The feed rules are the same at 24 and at 241 GHz, because dimensions scale with λ. What does not scale is the world around the feed: machines, screws, metal roughness, the atmosphere. That is why mm-FeedLab has tools that are not needed at 10 GHz.

| What | Why it matters above 24 GHz | Where in mm-FeedLab |
|---|---|---|
| **Tolerances** | at 241 GHz λ = 1.24 mm: an error of 10 µm is already λ/124. The recommended tolerance falls from ±0.1 mm (24 GHz) to **±0.005 mm** (241 GHz) | §9.6, §9.7, §22.2 |
| **Flanges** | from 47 GHz the flanges are round (UG-383, UG-387) and the waveguide is aligned only by the pins: an offset of 50–150 µm in WR-4 or WR-3 reflects as much as a mediocre feed | §9.7, §22.3 |
| **Roughness and plating** | δ falls below 0.2 µm: a milled finish (Ra 1.6 µm) can double the losses; silver plating thinner than 3 δ lets the metal underneath carry current | §10.5, §22.1 |
| **Guide to the preamplifier** | a few centimetres of WR-4 lose tenths of a dB, which become kelvins of noise | §10.5 |
| **Atmosphere** | zenith attenuation grows with humidity: 0.4 dB at 24 GHz, about 2 dB at 241 GHz | §9.1, §10.5 |
| **Plate** | the mismatch of the plate and that of the feed add up: optimising them together gives total S11 below −40 dB | §14.2 |
| **Cutter** | below 200 GHz the smallest cutter is Ø0.3 mm, above it Ø0.2 mm: corner radii and steps must respect it | §14.3, §22.5 |

{GLOSSARY}

## 3. Every function at a glance

This chapter lists **every function** of mm-FeedLab, tab by tab. Each entry points to the chapter that explains it in detail.

### 3.1 Sidebar (§6)

- Choice of the amateur **band** (24.048, 47.088, 76.032, 122.25, 134.928, 241.92 GHz and, at the top, 10.368 GHz «10.368 GHz (3 cm)») or of **any frequency** with **Other frequency…**; the band name is shown below it (1.2 cm, 6 mm, 4 mm, 2.5 mm, 2 mm, 1.2 mm, 3 cm).
- **Band locked** once the feed is chosen, with **🧭 Start again from the Guided procedure** (§6.5).
- **Name and version** at the top of the sidebar (📡 mm-FeedLab {VERSION}), with «Feed/Illuminator Design LAB» and «for millimetre-wave bands» below it.
- **Summary** of the chosen dish (type, D, f/D, opening angle) and feed.
- **ℹ️ About materials**: comparison table of 27 materials (conductivity, roughness, losses relative to copper, machinability, price, availability, weather resistance, treatments, pros and cons).
- **Feed material** (at start-up **Aluminium 6082/6061 T6**) with σ, skin depth δ at your frequency and a practical note.
- **Rectangular waveguide** WR of the band (sizes the plate, the drilling and the base); from 47 GHz up, where the flanges are round, the field is called **Waveguide, round flange** (down to WR-4 and WR-3 at 241 GHz).
- **Feed base** circular or square like the flange.
- **Language** (Italiano / English), **ℹ️ Credits**, **🔄 Check for updates**, **📖 Manual**, **🐞 Report a problem**, **🩺 Diagnostic info**, openEMS status, **⏻ Close mm-FeedLab** (browser version).

### 3.2 🧭 Guided procedure (§7)

- Dish from the **catalogue** (11 manufacturers, 36 models, with the source of every figure) or **custom** (offset with four ways of entering the data; prime focus with f/D or depth).
- **I measured my dish**: measured axes and depth instead of the datasheet.
- **Dish summary**: equivalent f/D, opening angle, D in λ, HPBW, gain at 60 %, Ruze loss from the surface accuracy.
- Options: **polarisation**, **goal** (gain, G/T, minimum noise), **workshop tools**, **fast-simulation estimate**.
- **Dish illumination** automatic or with the **edge taper** you choose: illumination along the diameter, illuminated dish in 3D, spillover, illumination efficiency, areas within −3 and −10 dB, design f/D.
- **🔎 Find the best feed**: ranking of the feeds with estimated η, optimum f/D, size, reasons and cautions; **➡️ Use this feed**.

### 3.3 📐 Feed design (§8)

- **Feed type** (13 types), **internal dimensions** all editable with name and symbol, colours for lengths, diameters and angles.
- **Wall thickness** and **base thickness** (automatic or yours).
- **Dimensioned axial section**, with the dimension under the mouse highlighted in orange and its name on the drawing; total length, size, recommended tolerance, design-rule notes, "Designed for f/D …".
- **🛠️ CNC machining of the outside**: simplified outer profile and fillets, without touching the inside.
- **Apply changes / Reset design**; openEMS reminder for large changes.

### 3.4 🎛️ Laboratory (§9)

- **Use case**: TX/RX/EME goal, elevation, LNA NF, line loss, surface RMS, zenith attenuation.
- **Dimension sliders** and **result compared with the starting design**: Δ S/N, efficiency, gain, G/T, antenna temperature, S11, taper; ohmic loss, **Tsys** broken down.
- Variant/design pattern with the −10 dB points; efficiency vs f/D.
- **💡 Advice** in plain words, **🔬 Sensitivity**, **🤖 Automatic optimisation**.
- **🎯 Fabrication tolerances and yield** (Monte Carlo), critical dimensions, tolerances in the PDF drawing, **🛡️ Robust optimisation**.
- At 122, 134 and 241 GHz: **📏 Millimetre-wave tolerances: feed + plate + flange** (Monte Carlo in µm, return loss of flange misalignment).

### 3.5 📈 Simulation & S11 · 🌐 3D pattern · 🧊 3D model (§10–§12)

- **S11** over the band (smooth-walled feeds), **mode content** at the aperture, E/H **pattern** with −10 dB and dish rim, **efficiency vs f/D** broken down, phase centre, HPBW, sidelobe, theoretical and real gain.
- **🛰️ Dish + feed system**: real losses (finish, plating, guide to the preamplifier), blockage, Ruze, mismatch, antenna temperature and **G/T** for prime focus, offset and Cassegrain, with the comparison of the finishes.
- Use of the **openEMS full-wave pattern** instead of the fast one.
- **3D pattern** with adjustable dynamic range; **3D model** of the real solid with a quarter cut.

### 3.6 🔩 Assembly · 🔲 WR plate · 📄 Drawing & STEP (§13–§15)

- Five **assembly schemes**, metric or UNC screws, **Advanced** menu with every hole, thread, counterbore, screw, pin, plate size and thickness; **section of the stack** and **live 3D** with warnings; **🔍 3D detail of the plate – feed coupling** with the threads, plate counterbores on the waveguide side, view from above or **from below (waveguide side)** and hole check.
- **Plate**: polarisation, circular-guide Ø, cutter radius, **1, 2 or 3 steps** (one piece or stacked plates), **plate optimised together with the feed** (openEMS, total S11), enlarged windows and **steps in 3D**, plate **PDF** and **STEP**.
- Feed **PDF drawing** (dimensioned section, table of dimensions, title block, sheet of the drilled flange, tolerance table), **STEP**, **STL**, **JSON parameters**, **openEMS script** and **CST macro** with an estimate of cells, RAM and run time.

### 3.7 🖥️ Full-wave openEMS (§16)

- Guided **① Installation** (Windows), check of the Python bindings and of the Python version, notice of new versions.
- **② New analysis**: single, mesh convergence, parameter sweep, **plate optimised with the feed**; cells per λ in the feed and in air, grading, symmetry, full sphere, E field for ParaView, calibrated estimate of cells, RAM and run time, geometry preview; check box **Include λ/4 plate + WR waveguide (complete assembly)** to simulate WR waveguide, plate and feed together.
- **③ Simulations**: status, log, stop, open folder, delete.
- **④ Results**: S11, patterns, efficiency, gain, G/T, phase centre, comparison between simulations, convergence check, HTML report, upload of a `results.json` from another PC.
- **⑤ Space mapping**: openEMS corrects the fast model until the full-wave result stops improving.

### 3.8 📦 Project outputs · 🧪 Measurements vs simulation · 🖨️ LNB holder ring · ℹ️ Credits (§17–§19, §13.7)

- Eleven **documents** to choose from (PDF, CSV, JSON, STEP/STL, scripts; the plate as PDF + STEP) and five **CNC files** (DXF and G-code for lathe and mill, tools and tolerances sheet), a **ZIP** with everything, automatic copy to the **output folder** with **📂 Open the folder**, **📂 Open a project file**, **🌐 Projects from the public repository**, **📊 Compare projects**.
- Measured **① S11 / VSWR** (Touchstone or CSV) with cable correction; measured **② Radiation pattern**; **③ Sun and cold sky** (antenna temperature and efficiency from the measurement); **④ Pattern from CST / HFSS / GRASP**; practical measurement guide; measurements saved in the project.
- **🖨️ LNB holder ring** (round feeds at 10 and 24 GHz): a 3D-printed ring that opens, to clamp the feed in the LNB holder, STEP and STL, choice of material (§13.7).
- **Credits**: author, GPL v3 licence, contributors, technical sources, dish data, libraries.

## 4. Installation, start-up and updates

### 4.1 Windows (recommended)

1. Open the **Releases** page of the GitHub repository **IZ0JNY/FeedLab-mm** and download the latest version.
2. Choose one of the two packages:
   - **Installer** `mm-FeedLab-Setup-x.y.exe` — no administrator rights needed; mm-FeedLab appears in the Start menu with two entries: **mm-FeedLab** (its own window) and **mm-FeedLab (in the browser)**. The **language** is chosen during installation.
   - **Portable** `mm-FeedLab-x.y-portable.zip` — extract it to any folder and double-click `mm-FeedLab.bat`. It installs nothing; the language follows Windows and can be changed in the sidebar.
3. Optional: check the downloaded file against `SHA256SUMS.txt`, published with the release.

**mm-FeedLab next to FeedLab.** mm-FeedLab is a program of its own: it installs in `%LOCALAPPDATA%\Programs\mm-FeedLab`, with its own Start-menu entries, icon and settings. If you already have FeedLab or cm-FeedLab, they stay where they are and work as before.

**SmartScreen warning.** As long as the installer is not digitally signed, Windows **SmartScreen** may say "Windows protected your PC": click **More info → Run anyway**. Signing is prepared: when the certificate arrives (SignPath Foundation), `mm-FeedLab-Setup-x.y.exe` will be signed with a verified publisher and the warning will go away. The portable zip and the AppImage are not signed.

mm-FeedLab opens in its own window (Microsoft Edge WebView2, included in Windows 10 and 11). Without WebView2 it opens in the default browser. While the program starts, the **start-up window** shows a copper 47 GHz corrugated feed and the «starting…» bar.

**Updating.** Installing a new version over the old one updates the existing installation: same folder, same Start-menu entries. Settings, projects and openEMS simulations are kept (§4.6). If mm-FeedLab is already installed the installer says so and asks whether to overwrite it: only the program files are replaced, the **output** folder with your projects stays as it is.

### 4.2 Linux (AppImage)

Every release also contains `mm-FeedLab-x.y-x86_64.AppImage`, with Python and all the libraries inside:

```
chmod +x mm-FeedLab-x.y-x86_64.AppImage
./mm-FeedLab-x.y-x86_64.AppImage
```

The native window uses GTK/WebKit2 (present in almost every desktop distribution); if they are missing, mm-FeedLab opens in the browser.

### 4.3 From the sources (Linux, macOS, Windows)

```
git clone --recurse-submodules https://github.com/IZ0JNY/FeedLab-mm
cd FeedLab-mm
pip install -e .
feedlab-gui
```

The calculation engine is in the `core/` submodule (FeedLab-core): if you cloned without `--recurse-submodules`, type `git submodule update --init`. Python 3.10 or newer is required. Alternatively `streamlit run feedlab/app.py` opens the interface in the browser.

### 4.4 Versions

**mm-FeedLab 1.0** is the sixth version of mm-FeedLab (after 0.4, 0.5, 0.6, 0.7 and 0.9). It does not expire and has no usage limits; it is free software under the GPL v3 licence. The version number is at the top of the sidebar and in the ℹ️ Credits tab; quote it when you report a problem.

### 4.5 New versions

At every start mm-FeedLab asks GitHub for the latest release of mm-FeedLab and that of **cm-FeedLab**, the twin program for the centimetre bands (23 to 3 cm, 1.2–10 GHz). If there is a newer version of mm-FeedLab, the **🆕 New version available** window opens with **what's new** (in your language) and the **⬇️ Download the new version** button. If a new version of cm-FeedLab is out, the same window says "**cm-FeedLab** … is out" with the **⬇️ Download cm-FeedLab** button; each version of cm-FeedLab is announced only once. At any time you can press **🔄 Check for updates** in the sidebar: it answers with the new version, with "You already have the latest mm-FeedLab.", or with the exact reason why GitHub does not answer, and below it also gives the latest version of cm-FeedLab.

GitHub's certificate is checked by **the operating system**, as the browser does: the check also works with antivirus programs that inspect HTTPS connections. No personal data is sent.

### 4.6 Where mm-FeedLab keeps its data

| What | Where |
|---|---|
| Settings, current project saved automatically, log | configuration folder: `%APPDATA%\mm-FeedLab` on Windows, `~/.config/mm-FeedLab` on Linux |
| openEMS simulations (one folder per simulation) | *Documents\mm-FeedLab\openEMS*; each simulation opens with **📂 Open folder** in ③ Simulations |
| openEMS installed by the guided procedure | `%LOCALAPPDATA%\Programs\openEMS` (proposed, can be changed) |
| Files generated in 📦 Project outputs (PDF, STEP, STL, DXF, G-code, ZIP) | `output\<file name>` folder inside the mm-FeedLab folder (on Linux next to the .AppImage file); if it is not writable, *Documents\mm-FeedLab\output* (§17.1). You can also download them with the ⬇️ buttons |
| Name and callsign («Designed by», §4.7) | `author.json` in the configuration folder |

The **open project** is saved automatically, in the background, every time it changes: **EMELab** (the twin program for EME link budgets) also reads it with its *Take from mm-FeedLab* button.

### 4.7 Name and callsign at the first start

At the first start mm-FeedLab opens the **👤 Name and callsign** window: enter your name and your amateur radio callsign. They appear in the title block of every PDF drawing of the feed and of the plate (row **Designed by**), at the bottom of the PDF report pages and in every DXF (a «Designed by: …» text line below the drawing), and they are saved in the project files: whoever receives one of your drawings or a shared project knows who made it. When you open a project made by someone else, the sidebar says «Project by …».

With **Later** the drawings come out without a name and the window opens again at the next start. The data stay on the computer and are never sent anywhere; change them at any time with the **👤 Name and callsign** button in the sidebar (§6.3).

### 4.8 Example projects

The **📘 Open example** button, at the top of the sidebar, opens an example feed for every band (10.368, 24.048, 47.088, 76.032, 122.25, 134.928 and 241.92 GHz), with its dish, the WR waveguide with the λ/4 plate, efficiency, gain and G/T. The examples are not in the installer: mm-FeedLab downloads them at that moment from the `esempi` folder of the GitHub repository, so they are updated without installing a new version. An Internet connection is needed; without one, mm-FeedLab says so and gives the address of the folder. Every example carries its author's callsign. The example replaces the open project.

## 5. The screen at a glance

![mm-FeedLab at start-up: no default choice]({IMG}/s01_start.jpg)

### 5.1 Sidebar and tabs

The window has two parts:

- the **sidebar** on the left: band, material, waveguide, feed base and the service buttons;
- the **tabs** at the top, to be used from left to right. The tab bar wraps onto several rows, so every tab is visible without scrolling.

| Tab | What you do there | Chapter |
|---|---|---|
| 🧭 **Guided procedure** | choose dish, goal, workshop and illumination; mm-FeedLab ranks the suitable feeds | §7 |
| 📐 **Feed design** | see and edit every dimension; wall and base thickness; CNC outer profile | §8 |
| 🎛️ **Laboratory** | variants, Δ S/N, noise budget, sensitivity, optimisation, tolerances | §9 |
| 📈 **Simulation & S11** | S11, modes at the aperture, pattern with −10 dB angle, efficiency, phase centre, G/T | §10 |
| 🌐 **3D pattern** | radiation pattern of the feed in 3D | §11 |
| 🧊 **3D model** | the solid of the feed, with the drilled base, rotatable | §12 |
| 🔩 **Assembly** | how feed and plate are fixed to the external waveguide | §13 |
| 🔲 **WR plate** | plate to the WR waveguide: 1, 2 or 3 steps, optimised together with the feed, views, steps in 3D, PDF and STEP | §14 |
| 📄 **Drawing & STEP** | PDF drawing, STEP, STL, openEMS and CST scripts | §15 |
| 🖥️ **Full-wave openEMS** | full-wave check, optional but recommended | §16 |
| 📦 **Project outputs** | feasibility, documents, CNC files, project file, public projects, comparison, price estimate | §17 |
| 🧪 **Measurements vs simulation** | your measurements over the simulation | §18 |
| ℹ️ **Credits** | author, licence, contributors, sources | §19 |

### 5.2 No default choice (except the material)

**At start-up there is no default choice**, except the **feed material**, which starts as **Aluminium 6082/6061 T6** (change it whenever you like, and an opened project keeps its own). Until you choose **frequency**, **dish** and **feed type**, the tabs show a short message such as "To start, select: band, dish", with what is missing and where to choose it. This way no result ever comes from a value you did not decide.

### 5.3 The invitation to validate

Every **5 changes to the feed geometry** (feed type, band, inner dimensions, wall thickness) a notice appears for a few seconds inviting you to run a simulation in the 🖥️ Full-wave openEMS tab: it is slower but more accurate than the fast simulator, validates the data and shows whether the two results converge. It is only a reminder. Screws, holes, mounting scheme, base, CNC options and material do not count: they do not change the simulation.

### 5.4 An interface that answers at once

The heavy calculations (mode matching, 3D models with OpenCascade, the complete project for the automatic save) are **cached** and recomputed only when the data they depend on change; the project is saved in the background.

In many parts of the app a click or a slider **updates only that part**, not all 13 tabs: in the Laboratory the 🔬 Sensitivity, 🤖 Automatic optimisation and 🎯 Fabrication tolerances and yield sections and the robust optimisation; the **Dynamic range (dB)** slider of the 🌐 3D pattern; the **Quarter cut** box of the 🧊 3D model; the simulator scripts in Drawing & STEP; **📊 Compare projects** and the whole **🧪 Measurements vs simulation** tab. The real 3D models (drilled base, square base, plate) are not recomputed at every click if the geometry does not change. **Apply the optimum to the design** and **Apply the robust design**, instead, refresh the whole page, so drawing, STEP and openEMS use the new dimensions at once.

**Number fields without Enter.** The number you type in a field is taken by itself about one second after the last key: there is no need to press Enter. If it is outside the limits of the field, mm-FeedLab uses the nearest limit and a red line appears under the field, for example «⚠️ Out of range: minimum 0.05, maximum 5. Using 5.».

While a calculation is running, Streamlit's indicator appears at the top right; the long calculations (feed search, tolerances, optimisation) have their own waiting message.

## 6. The sidebar, field by field

![Sidebar after choosing band, material, dish and feed]({IMG}/s02_sidebar.jpg)

### 6.1 Design

| Field | What it is | Notes |
|---|---|---|
| **📡 mm-FeedLab {VERSION}** | program name and **version**, at the top of the sidebar, with «Feed/Illuminator Design LAB» and «for millimetre-wave bands» below it | quote it when you report a problem |
| **📘 Open example** | an example feed for every band, downloaded from the GitHub repository | §4.8 |
| **Band** | operating frequency | at the top **10.368 GHz (3 cm)**, always selectable, then 24.048, 47.088, 76.032, 122.25, 134.928, 241.92 GHz; or **Other frequency…** (field **Frequency (GHz)**, to the MHz, up to 260 GHz). Once the feed is chosen the band stays fixed (§6.5) |
| **Band** (below the list) | ham name of the band: 1.2 cm, 6 mm, 4 mm, 2.5 mm, 2 mm, 1.2 mm, 3 cm | not shown with **Other frequency…** |
| **Dish / Feed** | summary of the dish (offset or prime focus, D, f/D, opening angle) and of the feed | appears once chosen |
| **ℹ️ About materials** | comparison table of the materials | see §6.2 |
| **Feed material** | the metal or plating of the feed, in alphabetical order; at start-up **Aluminium 6082/6061 T6** | sets conductivity σ and roughness → ohmic losses and noise; below: σ, **skin depth δ** at your frequency and a practical note (§22.1) |
| **Rectangular waveguide** (from 47 GHz: **Waveguide, round flange**) | the WR waveguide the feed is fixed to through the λ/4 plate | only the waveguides of the band: 24 GHz **WR-42**, 47 GHz **WR-22** or **WR-19**, 76 GHz **WR-12** or **WR-10**, 122 and 134 GHz **WR-8** or **WR-6**, 241 GHz **WR-4** or **WR-3**, 10 GHz **WR-90** or **WR-75**. Sizes the plate, the drilling and the square base (from 47 GHz round MIL flange and round base) |
| **Feed base** | **Circular** or **Square** | square (default at 24 and 10 GHz) only for standard square flanges: side equal to the flange (WR-90 41.40 mm, WR-75 38.30 mm, WR-42 22.41 mm); it widens by itself if holes or counterbores need it. With round flanges (from 47 GHz) the base is circular |

### 6.2 About materials

![About materials: comparison with coloured-dot ratings]({IMG}/s03_materials.jpg)

For each material the window shows conductivity, roughness, density and **losses relative to copper**, then coloured-dot ratings (red = poor … green = excellent) for **machinability**, **price**, **availability**, **weather resistance** and **treatments** (silver plating, gold plating, protection), with **pros** and **cons** in plain words. The chosen material is highlighted in yellow. Materials carrying the name of an online CNC service (JLCCNC, PCBWay, Weerg) are those that service machines, with its standard finish.

### 6.3 Service buttons

| Button | What it does |
|---|---|
| **Lingua / Language** | Italiano or English; chosen in the installer, here it is mainly for the portable version. The whole interface, the PDFs and the messages change language |
| **ℹ️ Credits** | author, version and every source (like the Credits tab) |
| **👤 Name and callsign** | your name and callsign, written under «Designed by» in drawings, reports, DXF and project files (§4.7); below it, the current value |
| **🔄 Check for updates** | asks GitHub whether there is a newer version (§4.5) |
| **📖 Manual** | downloads this manual as a PDF in the chosen language |
| **🐞 Report a problem** | opens the GitHub issue page with version, feed and band already filled in |
| **🩺 Diagnostic info** | opens a window with a text ready to copy (see below) |
| **openEMS (optional)** | "✅ ready" if openEMS and its Python bindings work, otherwise it points to the Full-wave openEMS tab |
| **⏻ Close mm-FeedLab** | browser version only: stops the program (running openEMS simulations go on) |

### 6.4 Diagnostic info and error log

![The «🩺 Diagnostic info» window: text to copy, save as a file or paste into the bug report]({IMG}/s40_diagnostics.jpg)

**🩺 Diagnostic info** opens a window with a text ready to copy (📋 icon at the top right of the box) containing:

- mm-FeedLab version, operating system, Python and package versions (numpy, scipy, streamlit, cadquery…);
- openEMS: version, folder, last 3 simulations with their status, any error and the last lines of the log;
- current project: feed, frequency, material, f/D and diameter of the dish;
- the last 60 lines of the log file.

In the window: **💾 Save as file** (.txt), **📂 Open the log folder**, **🐞 Report a problem** (the GitHub page has a "Diagnostic info:" line where you paste the text). **mm-FeedLab sends nothing by itself**: you copy the text.

**The log.** Every error, including those the interface shows only as a short message or not at all and those of background processes, goes to `logs/feedlab.log` in the configuration folder: `%APPDATA%\mm-FeedLab\logs` on Windows, `~/.config/mm-FeedLab/logs` on Linux. The file rotates at 1 MB and keeps 3 old copies.

### 6.5 The band stays fixed for the whole project

![Band change refused: yellow warning and «🧭 Start again from the Guided procedure» button]({IMG}/mm_band_refused.jpg)

The band you choose at the start, together with the dish, **stays the same for the whole project**. Feed, plate, WR waveguide, flange, screws, tolerances and simulations all depend on the frequency: changing it halfway would leave parts designed for another band.

- As long as there is no feed type, the band can be changed freely.
- As soon as there is a feed (chosen in the guided procedure, in 📐 Feed design or coming from an opened project), a change of **Band** or **Other frequency…** is **refused**: the list goes back to the project's band and a yellow warning appears below it: **«Band change not allowed: the frequency stays at X GHz for the whole project. To change it, start again from the Guided procedure.»**
- The **🧭 Start again from the Guided procedure** button drops the chosen feed, unlocks the band and takes you to the 🧭 Guided procedure tab; dish and material stay. Then choose the new band and the feed again.
- **Opening a project** (§17.3) brings its band: that is not a refused change.

## 7. 🧭 Guided procedure

![Guided procedure with a catalogue dish]({IMG}/s04_wizard.jpg)

The tab has three columns: **dish** (left), **options** (centre) and **dish summary** (right).

### 7.1 Catalogue dish

Choose **Commercial catalogue (datasheets)**, then **Manufacturer** and **Model** (in alphabetical order). The catalogue contains **36 dishes from 11 manufacturers**:

| Manufacturer | Models |
|---|---|
| Channel Master | 1 m · Type 123 1.2 m · Type 243 2.4 m (Andrew / Skyware) |
| Dish Network | 18" |
| Edmund Optics | 12", 18", 24" paraboloids (prime focus) |
| Fracarro | RO125AP |
| Fuba | DAA 650 · DAA 780 · DAA 850 · DAA 110 · DAL 800 |
| Gibertini | OP 65 XP · OP 75 XP · OP 85 XP · OP 100 XP · OP 75 LN · OP 85 LN · OP 125 L · OP 150 S · OP 150 L |
| Kathrein | CAS 60 · CAS 90 · CAS 120 · CAS 180 |
| Prodelin | 1.2 m Series 1123/1125 · 1.8 m Series 1183/1184 · 2.4 m Series 1250/1251 |
| RCA | DSS 18" |
| SHF Microwave | 300 mm f/D 0.6 (prime focus) |
| Triax | TDS 80LG · TDS 80A · TDS PRO 65 · TDS PRO 80 · TDA 64 |

Below the model you find the **source** of every figure and a table: type (offset or prime focus), outer size, active area, manufacturer's f/D, **focal length** (and where it comes from), offset angle, required illumination, declared efficiency, gains at the datasheet frequencies, LNB collar and material.

**Kathrein CAS.** The CAS dishes are not square reflectors: the **CAS 120** measures 1234 × 1335 mm (technical data of the Kathrein manual), with a focal length of ≈ 747 mm (f/D 0.61 on the width) and a 22.4° offset **estimated** from the axes with the same rule used for the Channel Master 243 (lower rim on the axis). The **CAS 90** has a diameter of 987 mm and the datasheet gains; for the CAS 60 and CAS 180 the long axis is estimated with the ratio of the CAS 120 and the focal length has to be measured. Estimates are marked as such in the table.

**I measured my dish.** Tick the box to enter **long axis**, **short axis** and **maximum depth** (up to 12 m): your measurements are more accurate than many datasheets. If the **focal length is not published**, the table says so and the box is already ticked: stretch a string across the rim along the long axis and measure the maximum depth from the string to the surface.

### 7.2 Custom dish

| Dish type | Available data | Fields |
|---|---|---|
| **Offset (TV/sat)** | Diameter + f/D (as in datasheets) | diameter / width, offset f/D (f / width) |
| | Reflector measurements (axes + depth) | long axis, short axis, maximum depth |
| | Diameter + focal length | projected diameter, focal length of the parent paraboloid, distance axis → lower rim |
| | Diameter + illumination angle | projected diameter, required illumination angle (total °) |
| **Prime focus** | f/D | diameter, f/D |
| | Depth at the centre | diameter, depth |

Offset dishes are treated as an **equivalent circular aperture** with the equivalent f/D seen by the feed.

The dish dimensions (diameter, axes, depth, focal length, distance axis → rim) are entered in **cm**, in 0.1 cm (1 mm) steps; **I measured my dish** uses cm too. It is the only exception to mm: the program always works in mm and saved projects do not change.

### 7.3 Dish summary

After opening a **project** or an **📘 example**, **📂 Dish in use: … (from the open project)** appears under the dish choice: it is the project's dish, the same as in the sidebar. If you choose another one here, it replaces it.

The right-hand column shows the **f/D** (equivalent for offset dishes), the **opening angle** seen from the focus, the **diameter in λ**, the beam **HPBW**, the **gain at 60 %** efficiency and the **Ruze loss** for the **Surface accuracy RMS (mm)** you enter (0.2 mm by default).

### 7.4 Options

| Field | Choices | What changes |
|---|---|---|
| **Polarisation** | Linear · Circular | circular adds a polariser (septum or dielectric) to the advice |
| **Goal** | Maximum gain (TX/terrestrial) · **Maximum G/T (RX, EME, sun)** — default · Maximum RX performance (minimum noise) | G/T and RX design the feed for a slightly larger f/D (softer edge illumination: less spillover and less ground noise); RX also prefers feeds with low side and back lobes |
| **Workshop tools** | Lathe / CNC · Sheet metal and soldering only | with sheet metal, open waveguide and W2IMU are preferred |
| **Fast-simulation estimate** | yes / no | runs mode matching on every candidate (~20 s): the ranking uses the computed pattern instead of the tabulated one |
| **Dish illumination** | **Automatic (recommended)** · Edge taper chosen by me | see §7.5 |
| **Edge taper (dB)** | 6–25 dB, default **10 dB** | active with "Edge taper chosen by me" |

### 7.5 Dish illumination

![Dish illumination: profile, illuminated dish in 3D, spillover and taper]({IMG}/s05_illumination.jpg)

The **edge taper** says how much weaker the signal at the rim of the dish is than at the centre: it is the sum of the feed pattern at that angle and the space loss, because the rim is farther from the focus than the vertex.

- **Automatic**: the feed is designed for the chosen goal; the box shows the resulting taper (for example about 12.8 dB on an f/D 0.69 dish with the G/T goal).
- **Edge taper chosen by me**: you set the taper; mm-FeedLab designs the feed for the f/D that gives it.

**The illumination really changes the feed.** Every tab builds the feed for the resulting **design f/D**, updated at once when you move the taper. Feed design shows it in words: "Designed for f/D 0.65: edge taper 10.0 dB on the dish (f/D 0.69)".

The **☀️ Dish illumination** box shows:

- the **illumination along the diameter**, with the −3 and −10 dB lines;
- the **illuminated dish** in 3D (bright = more signal, −3/−10 dB rings, feed at the focus and illumination cone);
- the **spillover**, the **illumination (taper) efficiency** and their product;
- the **area within −3 and −10 dB** and the **design f/D**.

| Edge taper | Typical use |
|---|---|
| 8–10 dB | maximum gain, terrestrial TX; more spillover |
| 10–12 dB | the classic optimum: about 81–82 % (spillover efficiency × illumination) |
| 12–16 dB | more G/T: EME and RX, less ground noise, slightly less gain |
| > 16 dB | very soft illumination: a good part of the surface is wasted |

The model uses a cos^q feed pattern (Balanis, Kildal); blockage, phase errors and losses are in the Simulation tab.

### 7.6 Find the best feed

Press **🔎 Find the best feed**: mm-FeedLab tries every feed suited to dish, goal, workshop and illumination and ranks them.

![Ranking of the candidate feeds]({IMG}/s06_ranking.jpg)

| Column | Meaning |
|---|---|
| **Feed** | name of the feed (author after the comma) |
| **Estimated η %** | efficiency on your dish: illumination × spillover × phase × cross-pol × blockage |
| **Feed's optimum f/D** | where this feed would perform best |
| **Size Ø mm** | blockage diameter (it matters on prime-focus dishes) |
| **Why / Caution** | reasons for the choice and limits, for example "check with openEMS" |

Choose the feed in **Feed to design** and press **➡️ Use this feed**: the feed is set and every tab uses it. You can also choose any feed directly in Feed design, without going through the ranking.

### 7.7 Feed types

| Feed | Range | Notes |
|---|---|---|
| **Axial Corrugated Feedhorn CT1DMK**, parametric calculation OE2IGL | 10–76 GHz (at 122/134 GHz with a yellow warning), f/D 0.33–0.9 (offset ≤ 0.8) | axial slots (OE2IGL v1.4); nearly identical E/H patterns; check with openEMS |
| **Chaparral 3 rings** | prime focus f/D < 0.33 | coaxial rings: check with openEMS |
| **Dual-Flare** | f/D 0.6–0.9, EME | step + cone + phasing cylinder + second cone; verified with openEMS at 24 GHz |
| **Dual-mode 'optimum' Skobelev**, W1GHZ | f/D > 0.9 | check full-wave before building; also available at 241 GHz |
| **Large W2IMU flare 30°**, W1GHZ/W1FKF | offset f/D 0.65–0.85, 47–241 GHz | 30° flare (W1GHZ/W1FKF) |
| **Open circular waveguide (coffee-can)** | small, deep dishes, f/D 0.25–0.4 | minimum blockage; beyond 0.95λ squint |
| **Pickett-Potter** | f/D 0.5–0.95, also above 76 GHz | TM11/TE11 ≈ 15 % (WA6KBL) |
| **VE4MA / Super-VE4MA (choke)** | prime focus f/D 0.35–0.45 | choke: check with openEMS |
| **W2IMU dual-mode** | offset / f/D 0.5–0.95 | W1GHZ rules; also available at 241 GHz |
| **W2IMU Dual-Mode Feedhorn**, parametric calculation OE2IGL | offset / f/D 0.5–0.95 | OE2IGL parametric calculation from the opening angle; also available at 241 GHz |

**241 GHz: only W2IMU and Skobelev.** At 241.92 GHz mm-FeedLab for now offers only the **W2IMU** family (W2IMU dual-mode, W2IMU OE2IGL, Large W2IMU) and the **Skobelev**: the smooth-walled feeds made of steps and cones, which can be turned to the ±5 µm tolerances of the band and which mode matching describes well. The same list applies in the guided procedure and in the **Feed type** list. If the dish is too deep for these feeds (f/D below about 0.5) a warning suggests a shallower dish or an offset; if you open a 241 GHz project with another feed, mm-FeedLab asks you to choose it again.

**Feeds optimised for one specific f/D.** Feeds optimised with openEMS for a particular f/D are not separate feed types: they are **project files** in the `projects/` folder of the repository, with PDF drawing and STEP model (for example f/D 0.4 at 10 and 24 GHz, 3 and 3.7 m dishes: corrugated, Chaparral, VE4MA, W2IMU, with the openEMS results stored in the file). They open from **📦 Project outputs → 🌐 Projects from the public repository** (§17.4) or with **📂 Open project**, and set feed, dish and dimensions in one go.

## 8. 📐 Feed design

![Feed design: editable dimensions and dimensioned section]({IMG}/s07_design.jpg)

### 8.1 Dimensions

| Field | Meaning |
|---|---|
| **Feed type** | every feed, in alphabetical order; changing it here is the same as "Use this feed" |
| **Wall thickness (mm)** | metal wall of the feed (proposed from the band, never less than 2 mm) |
| **Feed base thickness (mm)** | empty = **automatic** (at least 2.5 mm, more if holes, pins and screws need it); minimum 1 mm. Threads and screw lengths adapt; the thickness is highlighted in the feed section. With a solid body down to the bottom (Option 1) there is no base: the field is off and reads «no base: bottom of the solid cylinder» |
| **Internal dimensions** | they depend on the feed. Every field has the name of the dimension in your language and the symbol shown on the section (e.g. «cone length · flare_length»); **lengths in blue, diameters in green, flare angles in red** |
| **input_length** | lengthens the straight input waveguide: longer feed, same performance (useful to make room for the screws) |
| **Flare angles** | changing an angle recomputes the cone length; the diameters stay |
| **Apply changes** | **every** change, including wall and base thickness, is applied only when you press this button |
| **Reset design** | back to the dimensions of the design rule |

### 8.2 Section and notes

On the right you find the **axial section** of the feed with every dimension, the **total length**, the **size**, the **recommended tolerance** for the band, the notes of the design rule (open **Design rule data** for the starting values) and the line **"Designed for f/D …"** that comes from the illumination (§7.5). The base holes are chosen in the **🔩 Assembly** tab (§13).

Next to the side section there is the **View from the mouth**: the feed seen from its aperture, with the diameters as circles.

**Which dimension is which.** Hover over a dimension field on the left (for example «cone 1 length · L1»): the matching part turns **orange** on the drawing, in both halves of the section, and the field gets an orange outline; there is no text covering the part on the drawing. The other way round, hovering over the drawing shows a box with the **dimension's name** and its **value**, and lights up the field to edit. The drawing stays in view while you scroll through the fields further down. This works for every feed with an axial section.

![Mouse on a dimension field: the part turns orange on the section]({IMG}/s50_design_hover.jpg)

![Mouse on the drawing: name and value of the dimension]({IMG}/s51_design_hover_plot.jpg)

> **openEMS reminder.** If you change a dimension by more than 5 % or an angle by more than 2°, a note suggests checking the feed with openEMS. It is only advice: the fast solver remains valid, but far from the published rules a full-wave confirmation is wise.

### 8.3 CNC machining of the outside (optional)

![Options for CNC machining of the outside]({IMG}/s08_cnc.jpg)

| Field | Choices | Effect |
|---|---|---|
| **Outer profile** | Constant wall · Option 1 · Option 2 (they depend on the feed, see below) | simpler and cheaper on the lathe or CNC; metal is only added outside |
| **Outer fillet radius (mm)** | 0 = sharp edges | rounds the outer edges; it shrinks by itself where the wall would become too thin |

With **Option 1** the feed is a single cylinder as wide as the end of the 1st cone, over its whole length: the base is the bottom of the cylinder and the plate → feed screws go in from below into deep blind holes in the solid metal, as in IZ0JNY's 24 GHz W2IMU feed. Next to the choices a small preview shows both options; you can also **click the picture** to choose.

mm-FeedLab shows **only the options that really change the part** for the chosen feed and band; when none does, the box just says **«No options available»** and the fillet radius is left. The options depend on the feed:

| Feed | Option 1 | Option 2 |
|---|---|---|
| W2IMU, Skobelev, Pickett-Potter, Dual-Flare | solid cylinder up to the end of the 1st cone | tapered outside without recesses |
| Coffee-can, VE4MA, Chaparral and straight-tube feeds on the base | solid body as wide as the base and the plate, up to the choke or the mouth | conical transition from the rim of the base to the rim of the choke or of the mouth |
| Axial Corrugated | solid body as wide as the base and the plate, up to the corrugated disc | conical transition from the base to the corrugated disc |

With the screws from the feed side the space above the base is needed for the screw heads, so the options that widen the body are not there. When the solid body reaches the bottom, the base is the bottom of the body and its thickness is not chosen.

The **inside never changes**: the electrical performance stays the same.

### 8.4 Feed imported from a STEP file

If you have already drawn the feed in a CAD program, choose the last entry of **Feed type**, **Feed imported from a STEP file**, and load the .stp / .step file with **Import the feed's STEP file**. mm-FeedLab analyses it like its own feeds: S11, radiation pattern, dish + feed system and above all the openEMS simulation at 100 cells/λ.

- The feed must be a **body of revolution** (circular guide, cones, steps, chokes, axial corrugations) with the **input in an open circular guide**. The file units become mm; the file may be rotated, upside down or in inches.
- mm-FeedLab puts the input at the end with the narrower guide. If the axial section shows the mouth at the wrong end, tick **Swap input and aperture**.
- **input Ø**, **Aperture Ø**, **Length** and **overall Ø** appear. If the input guide is below the TE11 cutoff at the chosen frequency, a red warning says the feed cannot be fed.
- A square flange, screw holes and closed cavities do not change the field inside the feed: the notes under the section say how they were handled. A file with septa, fins, screws inside the guide or a rectangular horn is refused, with the reason.
- The **fast model** (Simulation & S11, 3D pattern) follows only the inner wall. If the feed has chokes, rings or slots the fast model is off: the reference is the 🖥️ Full-wave openEMS tab, which uses the file's whole profile.
- The **Laboratory** has no dimensions to vary: to change the feed, edit it in the CAD program and import it again. In **Assembly** the base and the holes stay as in the file: you only choose how the plate is fixed to the waveguide.
- The project file also contains the STEP file, so it reopens without looking for it.

## 9. 🎛️ Laboratory

The Laboratory is where you play with the feed: move the dimensions and see at once whether the link gets better or worse.

![Laboratory: use case and feed dimensions]({IMG}/s09_lab.jpg)

### 9.1 Use case

Open **Use case (dish, receiver, sky)**:

| Field | Meaning |
|---|---|
| **Goal** | TX — maximum gain · RX — maximum G/T (weak signals) · EME — gain + G/T (own echoes) |
| **Elevation** | antenna elevation: it matters for ground noise and the atmosphere |
| **LNA NF (dB)** | noise figure of the preamplifier |
| **Feed→LNA/PA line loss (dB)** | loss of waveguide, relay and transitions before the LNA |
| **Surface RMS (mm)** | accuracy of the dish surface (Ruze) |
| **Zenith att. (dB)** | atmospheric attenuation at the zenith; above 200 GHz it starts from 2 dB |

The use case also applies to the documents of **📦 Project outputs**.

### 9.2 Result compared with the starting design

![Result of the variant and system temperature]({IMG}/s10_lab_result.jpg)

Move the sliders in **Feed dimensions**: mm-FeedLab recomputes **Δ S/N**, efficiency, gain, **G/T**, antenna temperature, S11 and edge taper, and compares them with the starting design.

| Goal | Δ S/N |
|---|---|
| TX | ΔG |
| RX | Δ(G/T) |
| EME | ΔG + Δ(G/T) (the echo goes through the antenna twice) |

Below the values you find:

- the **ohmic loss** of the feed in the chosen material and the noise it adds;
- the **system temperature**: **Tsys = antenna temperature attenuated by the losses + noise of the losses (feed + line) + preamplifier**, and G/T = G − 10·log10(Tsys). Example at 10 GHz: with a 1 dB NF the preamplifier adds 75 K, with 2 dB 170 K; on a cold dish (antenna ~20–40 K) Tsys almost doubles and G/T drops by about 2.5–3 dB. That is why a good LNA matters so much;
- **spillover**, **illumination**, **phase**, **polarisation**, **blockage** and position of the **phase centre**.

The **pattern** (variant solid, design dashed) shows the **−10 dB points** in the E and H planes and the **dish rim**, with the angles in the subtitle (for example "−10 dB: 66.3° (E) / 71.3° (H) · dish: 79.6°"). The **efficiency vs f/D** chart has ticks every 0.1 and a dashed line at your dish.

### 9.3 Advice

![Advice in plain words]({IMG}/s11_lab_advice.jpg)

**💡 Advice** turns the numbers into sentences: for example "the rim is under-illuminated: a smaller aperture raises the efficiency", or "S11 gets worse: go back towards the design value". **✅ Apply these dimensions to the design** copies the variant into Feed design (and therefore into drawing, STEP, openEMS…).

### 9.4 Sensitivity

![Sensitivity: what happens when each dimension changes]({IMG}/s12_lab_sens.jpg)

**🔬 Sensitivity** → **Compute sensitivity (≈ 7 points per dimension)**: for every editable dimension mm-FeedLab computes how the result (Δ S/N, S11) changes when it moves around its current value. Steep curves mark the critical dimensions, flat ones the dimensions you can machine with wide tolerances.

### 9.5 Automatic optimisation

![Automatic optimisation]({IMG}/s13_lab_opt.jpg)

In **🤖 Automatic optimisation** choose the **Dimensions to optimise**, the **Maximum evaluations** and the maximum accepted **S11**, then press **Optimise for: …** (the goal of the use case). At the end you see the optimum dimensions, the gain in Δ S/N and the S11; **Apply the optimum to the design** carries them into Feed design.

Dimensions that can be optimised, per feed type:

| Feed | Dimensions |
|---|---|
| Open circular waveguide | guide Ø, length |
| W2IMU dual-mode | aperture Ø B, phasing length C, flare half-angle, input Ø A |
| W2IMU, OE2IGL | aperture Ø B, length C, flare half-angle, input Ø A |
| Large W2IMU | aperture Ø B, length C, flare half-angle |
| Skobelev · Pickett-Potter | aperture Ø, flare half-angle, Ø after the step |
| Dual-Flare | aperture Ø, phasing-cylinder Ø, phasing length, cone 2 length, Ø after the step, cone 1 half-angle, cone 2 half-angle |

### 9.6 Fabrication tolerances and yield

![Fabrication tolerances: yield and critical dimensions]({IMG}/s14_lab_tol.jpg)

| Field | Meaning |
|---|---|
| **Machining tolerance ± (mm)** | your workshop's tolerance (proposed from the band) |
| **Distribution of the dimensions** | Uniform within ±t (conservative) · Normal, ±t = 3σ (capable CNC) |
| **Allowed loss (dB)** | how much S/N you are willing to lose |
| **Maximum S11 (dB)** | the worst acceptable S11 |
| **🎲 Analyse tolerances (≈ 20 fast simulations)** | Monte Carlo: mm-FeedLab builds many feeds "as they will come out of the workshop" and simulates them |

![Tolerances: critical dimensions and the tolerance each one needs]({IMG}/s15_lab_tol2.jpg)

The result gives the **yield** (how many parts stay within the allowed loss and S11), the mean loss, the spread, the worst S11 and the **critical dimensions**, with the tolerance each one needs. Then:

- **📄 Use these tolerances in the PDF drawing** adds the table of critical tolerances to the feed drawing (§15);
- **🛡️ Robust optimisation** looks for dimensions that stay good *within the tolerances* (it maximises mean − k·σ instead of the nominal value alone); **Apply the robust design** carries them into Feed design.

### 9.7 📏 Millimetre-wave tolerances: feed + plate + flange (122, 134 and 241 GHz)

![Millimetre-wave tolerances: settings]({IMG}/mm_lab_mmtol.jpg)

At 122, 134 and 241 GHz the Laboratory has one more section. Here a few micrometres matter, and not only in the feed: the plate and the waveguide flange also shift the match. mm-FeedLab builds many parts «as they will come out of the workshop» and looks at the whole **waveguide → plate → feed**.

| Field | Meaning |
|---|---|
| **Machining tolerance ± (µm)** | the workshop tolerance in micrometres (proposed: 10 µm at 122/134 GHz, 5 µm at 241 GHz) |
| **Distribution of the dimensions** | Uniform in ±t (cautious) · Normal, ±t = 3σ (capable CNC) |
| **Flange alignment** | **UG-387 with standard pins** (typical play 71 µm, Kerr) · **UG-387 at the limit of the MIL tolerances** (152 µm) · **IEEE 1785.2 with precision dowels** (≈ 25 µm, indicative: the exact limit is in the standard) |
| **Largest flange offset (µm)** | how far the waveguide can move relative to the plate, in any direction |
| **Nominal S11 of the assembly (dB)** | the S11 of the plate optimised together with the feed (openEMS, §14.2); its phase is not known and is random in the Monte Carlo |
| **Accepted gain loss (dB)** and **maximum S11** | the limits that make a part good |
| **🎲 Analyse feed + plate + flange** | runs the Monte Carlo |

![Millimetre-wave tolerances: result]({IMG}/mm_lab_mmtol2.jpg)

The result gives the **yield** (parts with S11 and gain within the limits), the **typical S11** (50 % of the parts) and **worst S11** (95 %), the **gain** from 5 to 95 % including the mismatch loss, and the table **What weighs most on the S11**: feed dimensions (circular-guide profile), plate dimensions (a, b, radius, depth of every step) and flange offset, each with the reflection it adds in 95 % of the parts. So you know where accuracy is really needed: often it is not the feed but the flange pins.

**Flange misalignment.** The return loss of the offset is computed by mode matching of the offset junction of two rectangular waveguides (TE and TM modes). Checked against Kerr (ISSTT 2009): 71 µm in WR-3 at 330 GHz gives 18.4 dB (Kerr 19 dB), in WR-10 at 110 GHz 37 dB (Kerr 37 dB).

**Limits.** The plate is described by a line model calibrated on the nominal design: it holds for the variations, not for the absolute S11, which comes from openEMS. The offset between plate and feed is not in the model: the pins hold it.

## 10. 📈 Simulation & S11

![Fast simulation: S11 and mode content]({IMG}/s16_sim.jpg)

Every term of this tab (S11, VSWR, taper, spillover, phase centre, HPBW, G/T…) is explained in the **📖 Glossary** box under the title, with figures, and in §2.10.

### 10.1 Controls

| Control | Meaning |
|---|---|
| **Analysis band ± %** | width of the sweep around the operating frequency (1–20 %, default 6 %) |
| **Frequency points** | 5–41 (default 15) |
| **Modes (accuracy)** | 8, 12, 16 or 24 modes in the mode matching: more modes = more accuracy, more time |

### 10.2 S11 and modes

- **S11 at the TE11 input (mode-matching estimate)** over the band, with a line at the operating frequency; below it, S11 and return loss at the operating frequency and the computing time. The transition from the WR is not included: it is the λ/4 plate (§14).
- **Mode content at the aperture** relative to TE11: TE11, TM11, TE12… For Pickett-Potter and Skobelev mm-FeedLab compares the TM11/TE11 power ratio with the 15 % given by WA6KBL.

### 10.3 Pattern and efficiency

![Feed pattern with the −10 dB points and the dish rim]({IMG}/s17_sim_pattern.jpg)

The **feed pattern** shows the E and H planes, the **−10 dB points** (diamonds) and the **dish rim** (green dashed line), with "−10 dB: …° (E) / …° (H) · dish: …°" below the title. If the −10 dB angle is close to the opening of the dish, the edge taper is about 10 dB plus the space loss.

If you loaded an openEMS result (§16.5), the box **Use the loaded openEMS full-wave pattern** replaces the fast pattern with the full-wave one in every calculation of the tab.

![Dish efficiency vs f/D, phase centre, G/T]({IMG}/s18_sim_eff.jpg)

| Result | Meaning |
|---|---|
| **Dish efficiency vs f/D** | total, spillover, illumination, phase, cross-pol; ticks every 0.1; dashed line = your dish |
| **η on your dish** | efficiency at the real f/D |
| **Edge taper** | from the computed pattern |
| **Feed's optimum f/D** | with the efficiency it would give |
| **Phase centre** | position relative to the aperture: it is the point to put at the focus |
| **Dish HPBW, HPBW E/H, first sidelobe** | from the illumination of this feed |
| **Theoretical gain** | and "real ≈", 13 efficiency points lower, as on real dishes |

Below is the **🛰️ Dish + feed system** box (§10.5).

### 10.4 Choke, ring and corrugated feeds

For feeds with coaxial rings or chokes (**VE4MA / Super-VE4MA**, **Chaparral**) and with slots (**Axial Corrugated**) the fast simulation is not available: the tab says so and shows the design-rule data. The Guided-procedure ranking uses the efficiency published by the author. For these feeds **openEMS** (§16) is the reference: the validation page (§23) shows that the fast models tried underestimate them by 13–14 points.

### 10.5 🛰️ Dish + feed system: real losses, efficiency and G/T

![Dish + feed system: efficiency factors, gain, antenna temperature and G/T]({IMG}/mm_sim_system.jpg)

This box puts together everything between the sky and the preamplifier and gives the **G/T** of the real system, not of the ideal feed.

| Field | Meaning |
|---|---|
| **Setup** | **Prime focus**, **Offset** or **Cassegrain** (the feed looks at the subreflector; the dish f/D is meant as the equivalent f/D seen by the feed) |
| **Inner finish** | As stored with the material · Mirror polished (Ra 0.05 µm) · Polished (Ra 0.2) · Fine turned (Ra 0.4) · Ra 0.8 µm (asked of the CNC service) · Standard milled (Ra 1.6) · Rough milled (Ra 3.2) · 3D print metallised (Ra 6). At millimetre waves it weighs as much as the material |
| **Plating thickness (µm)** | only for silver- or gold-plated materials: below 3 δ the current reaches the metal underneath, and mm-FeedLab says so |
| **Feed and guide temperature (°C)** | for the noise of the losses |
| **Guide to the preamplifier** and **Guide length (mm)** | the WR section between the feed flange and the preamplifier (WR-4 and WR-3 included) |
| **Dish surface RMS error (mm)** | Ruze loss; the starting value is λ/30: measure your dish |
| **Feed S11 (dB)** | from the fast simulation; enter the openEMS or measured value if you have it |
| **Elevation**, **Receiver NF**, **Zenith atmospheric attenuation** | the attenuation starts from an indicative value per band (sea level, 7.5 g/m³ of water vapour, ITU-R P.676): it grows a lot with humidity above 100 GHz |
| **Feed blockage** / **Subreflector diameter** | prime-focus blockage comes from the feed; for Cassegrain enter the subreflector diameter; on an offset it is zero |

The result is a table of the **factors** (illumination, spillover, phase, cross-pol, blockage, surface, ohmic losses of feed and guide, mismatch) in % and dB, with the total, and next to it **System η**, **Gain**, **Antenna T at the preamplifier** and **G/T**. One line explains where Tsys comes from (sky, pattern, losses, receiver) and another the real losses: feed and guide compared with smooth metal, skin depth δ, roughness Rq and how much roughness multiplies the losses (at most 2 times, Hammerstad model). **Inner finishes compared** shows the same losses, the added noise and the G/T for every finish: the quickest way to decide whether polishing or silver-plating the inside is worth it.

**W2IMU on a deep prime-focus dish.** If the dish asks for a smaller aperture than the W2IMU can have (f/D 0.38, for example), mm-FeedLab uses the minimum aperture (1.22 λ) and a yellow warning suggests another feed.

### 10.6 📡 Scan of the real dish

At millimetre waves the dish surface counts as much as the feed. On every band, at the top of the **🛰️ Dish + feed system** box there is the optional part **📡 Scan of the real dish**: you import the 3D scan of your dish and mm-FeedLab compares it with the ideal paraboloid. Without a scan the box stays as before.

- **Import the dish scan**: STL (binary or ASCII), PLY (ASCII or binary), OBJ, or XYZ/CSV/TXT/ASC/PTS text with x y z on each line («;» with decimal comma is fine too).
- **File unit**: mm, cm, m or inch; mm-FeedLab proposes the most likely one.
- **Remove the scanner noise (average over N mm cells)**: averages the points over cells of about D/60.
- **Colour scale** in µm or mm and **Exaggerate the imperfections in the view** (true shape, ×10 to ×1000): they change only the view.
- **Use the scan in the dish + feed system**: D, f/D and RMS error of the scan go into the efficiency, gain and G/T budget (§10.5) instead of the catalogue data.

**Results.** Diameter (projected), focus f, f/D (for offset dishes the equivalent f/D), **RMS error** (half path, as Ruze uses it), the **Ruze @ f GHz** loss in dB and the peak. The **📍 Where to put the feed** box gives the focus in the scan coordinates, the distances from the vertex and the rims and, for offset dishes, the feed tilt.

**The colour 3D** rotates with the mouse: the surface is coloured with the error along the normal to the ideal paraboloid (red towards the focus, blue behind), with the colour bar in µm or mm and the focus and axis drawn. Below, the table **Zones that weigh most on the Ruze loss** splits the dish into centre, middle zone and rim, each in the four directions +x, +y, −x, −y (for offset dishes +x is the rim far from the axis), with area %, RMS, mean and share of the loss in % and dB: it tells where it pays to correct the surface.

The scan does not run a feed + dish simulation: it measures the surface and computes its effect with Ruze.

## 11. 🌐 3D pattern

![3D radiation pattern of the feed]({IMG}/s19_lobe3d.jpg)

The normalised **3D radiation pattern** of the feed, coloured in dB. The **Dynamic range (dB)** slider (from −60 to −15, default −35) sets the lowest level shown: with −20 you see the shape of the main lobe, with −50 also the side and back lobes. Axes: x = E plane, y = H plane, z = towards the reflector. Drag with the mouse to rotate it in every direction; zoom and save the image with the buttons of the chart toolbar (camera icon to save). The wheel scrolls the page. Open the Simulation & S11 tab first.

**3D views.** Every 3D view in mm-FeedLab uses an **orthographic projection**: no perspective effect, round parts stay round and the proportions are the real ones. When it opens, the whole part fills 90% of the frame.

## 12. 🧊 3D model

![3D model of the feed with a quarter cut]({IMG}/s20_model3d.jpg)

The **real solid** of the feed, the same as in the STEP and STL: inner and outer profile, circular or square base with holes, threads (at the tap-drill diameter) and counterbores. The colour follows the material. **Quarter cut (see inside)** removes a quarter of the part to show steps, cones and slots. Axis z = 0 at the input flange.

## 13. 🔩 Assembly

This tab decides **how the feed and the plate are fixed to the external waveguide stub**: the square WR-42 flange (or WR-90, WR-75 at 10 GHz) of your relay or LNA or, from 47 GHz up, a round MIL flange: UG-383 for WR-22 and WR-19, UG-385/UG-387 from WR-15 down to WR-4 and WR-3. The plate and the feed base always have **the same hole pattern as the standard flange**, in the same position.

![Assembly: scheme, section of the stack and holes]({IMG}/s21_mount.jpg)

### 13.1 Screws and scheme

**Screws**: **Inch (UNC)** or **Metric (M)**. The default is **Metric (M)** with square flanges (10 and 24 GHz) and **Inch (UNC)** with the round flanges from 47 GHz; if you change it by hand, your choice is kept even when you change band. With metric mm-FeedLab proposes the screw that fits the standard holes of the flange: WR-42 M3, WR-28 and every round flange from 47 to 241 GHz M2.5 (an M3 does not pass through the 3.05 mm holes); at 10 GHz WR-90 M4 and WR-75 M3. The hole diameters stay those of the standard flange. Below the Ø field the reference screw appears, for example «Ø3.10 mm · clearance hole for M2.5 screws»; only with UNC screws inches too: «Ø3.10 mm (0.122") · clearance hole for 4-40 UNC screws». Every other size in the app stays in mm. Then choose the **Assembly scheme**: the best scheme for your flange is marked **— recommended** and a green box explains why (square flanges: plate screwed to the base; round flanges: waveguide screws threaded into the base + pins).

| Scheme | How it is assembled | What mm-FeedLab sets |
|---|---|---|
| **Screws from the feed side** | the screws enter from the feed side, head in the counterbore of the base, go through base and plate and screw into the waveguide flange | clearance holes in base and plate (flange Ø rounded to the tenth: WR-42 3.07 → 3.1), counterbore in the base |
| **Screws from the waveguide side** | the waveguide screws go through flange and plate and screw into the base | threaded through holes in the base (24 GHz M3, 10 GHz M4…), clearance holes in the plate |
| **Plate screwed to the feed base with counterbored screws (waveguide screwed into the plate)** | the waveguide screws into the plate; 4 socket-head screws (WR-42: M2.5) in the plate counterbores fix it to the base | flange holes threaded M3 6H in the plate, 4 plate → feed screws on the axes (WR-42: at 9.00 mm), blind threaded holes in the feed; at the flange positions the base has **no hole** (default) or **through holes** only as room for the tip of the waveguide screws |
| **From 47 GHz: screws from the feed side + pins / waveguide screws threaded into the base + pins** | round MIL flange; the flange pins align everything | clearance or threaded holes (4-40 UNC, M2.5 with metric; also M2, 3-48 or 2-56, with a warning), pin holes in plate and base |
| **No holes** | fixing is up to you | nothing |

![Scheme with the plate screwed to the feed base]({IMG}/s22_mount_plate.jpg)

On the right, the **section** of the stack (external waveguide flange | plate | feed base | feed) shows where screws, threads and counterbores are, with the screw lengths. Every part has a **number** explained in the legend at the top right: 1 waveguide flange screw (with its name, e.g. M3 or 4-40 UNC), through hole (white around the screw), threaded hole (thread lines), counterbore for the head, alignment pin (silver), plate → feed screw (purple). With «No holes» the scheme says «no holes: fixing is up to you».

**Recommended screws.** Below the options, a blue box lists for each group of screws the nearest **commercial length** that does not bottom out (ISO 4762 / ASME B18.3; plate → feed screws: 2 × thickness rule), for example «4 × M3×12» or «4 × 4-40 UNC × 5/16" (7.9 mm)». When no commercial length fits exactly, mm-FeedLab proposes the next one with one or two **flat washers** under the head (ISO 7089 / SAE), draws it in 3D and reports it in the check (§13.5): one washer among the checks done, two as a yellow warning. At 47 GHz with metric screws, when the feed base needs an M2.5 with two washers, the check also suggests the feed-side scheme and the M2 thread with no washers (for example M2 × 8 mm). To compute them mm-FeedLab uses the **Thickness of the external waveguide flange (mm, measure yours)**: measure it on your flange. The 3D detail (§13.4) draws the screws at that length, and tooltips and the «Screw» column of the hole table show the same size.

When you change band, plate and assembly always use the feed's circular waveguide and the WR waveguide of the band chosen now. If one of the two is below cutoff, the error says which one, its cutoff and the minimum size, for example «24.048 GHz is below the cutoff of the feed's circular waveguide: Ø2.50 mm (0.098") has its TE11 cutoff at 70.27 GHz. At 24.048 GHz the diameter must be at least 7.31 mm (0.288")».

Below the 3D views of plate and feed there is the **🔍 3D detail of the plate – feed coupling** (§13.4).

### 13.2 Advanced: every detail

Open **⚙️ Advanced: holes, threads, counterbores, screws, plate**. Each scheme keeps its own settings: you can switch between them without losing them.

The options are split into **four tabs**: **🕳️ Feed-base holes**, **🔩 Waveguide → plate screws**, **🟣 Plate → feed screws** (with the round flange **📍 Alignment pins**) and **⬛ Plate: size**. Under the main choices (feed-base holes, threaded or through holes in the plate, counterbore, screw head) a row of **small cross-sections** shows what changes from one option to another; the one in use is framed in green with ✓.

![Advanced menu: holes and threads of the base]({IMG}/s23_mount_adv.jpg)

| Field | Default | Limits / notes |
|---|---|---|
| **Thread of the base holes** | 10 GHz M4 (or M3), 24 GHz M3 (M2.5, M2); UNC equivalents; MIL 4-40 | threaded through the whole base thickness |
| **Ø holes in the feed base** | flange hole rounded (WR-42 3.1) | from the screw size + 0.1 to the largest Ø that leaves **1 mm of metal** towards the nearest edge |
| **Counterbore for the screw head (horn side of the base)** | active with "screws from the feed side" | diameter and depth editable (M3: 6.5 × 3.1); the base thickens up to counterbore + 1.5 mm |
| **Flange holes threaded in the plate** | active with the "plate screwed to the feed base" scheme | 6H thread: the waveguide screws into the plate |
| **Ø flange holes in the plate** | as the base | one-millimetre-of-metal rule |
| **4 plate → feed screws (in the 4 free spots)** | active with the "plate screwed to the feed base" scheme | 24 GHz M2.5 or M2, 10 GHz M3 or M4; length = 2 × plate thickness |
| **Screw head** | **Automatic: socket head; on thin plates M2 Phillips pan head** | at 24 GHz, when less than 1 mm would be left under a socket-head counterbore, it uses M2 (2-56 UNC) Phillips pan-head screws ISO 7045, Ø4.0 × 1.6 mm, in a Ø4.4 × 1.7 mm counterbore; by hand: Socket head in a counterbore (ISO 4762), Phillips pan head in a counterbore (ISO 7045; M2.5 with a warning), Flat countersunk Phillips head (ISO 7046) |
| **Plate screw counterbore: diameter / depth** | standard for the head (M2.5: 5.5 × 2.5) | editable |
| **Waveguide screw (metric or inch)** (Waveguide → plate screws tab) | the standard screw of the flange (e.g. «M3 — standard for the flange WR-42») | every metric and UNC screw, whatever the Metric/Inch choice; yellow warning if it does not pass through the flange holes, if the play is minimal or if it is smaller than the standard; holes, recommended screws, 3D, PDF and feasibility follow the choice |
| **Holes for the alignment pins** | active with MIL flanges | through the plate; in the base a blind hole only where the pin reaches, which sticks out 2.54 mm like real pins |
| **Plate outer size (mm, empty = automatic)** | as the flange, larger if the plate screws need it (WR-42 + M2.5: 25.5 mm) | you can type your own (for example 27.86) |
| **Outer corner radius (mm)** | 2 mm (square plates) | |
| **Plate thickness (mm, empty = computed λ/4)** | the computed λ/4 | it changes **only if you set it**; a thicker body has a pocket on the feed side |
| **Feed-base holes at the flange positions** («plate screwed to the base» scheme) | No hole (the waveguide screws end in the plate) | or **Through holes** (only room for the tip of the waveguide screws); 3D, table, PDF and STEP follow the choice |
| **Thickness of the external waveguide flange (mm, measure yours)** | standard flange thickness | used for the recommended screws |

![Advanced menu: plate screws, size and thickness]({IMG}/s24_mount_adv2.jpg)

### 13.3 Live 3D and warnings

![Plate and feed with the drilled base in 3D]({IMG}/s25_mount_3d.jpg)

Below, the **plate** and the **feed with the drilled base** in 3D are **updated at every change**, with plate size and thickness and base thickness. mm-FeedLab also checks the assembly and warns you, for example:

- "the screw heads touch the feed body" → lengthen the input waveguide or use screws from the waveguide side; when the heads on the feed side would end up inside the horn (for example a WR-12), mm-FeedLab **narrows the outside of the feed** above the base and says so; if no wall is left it warns that the scheme cannot be assembled;
- "deep counterbore": when the counterbore of the plate → feed screws reaches 70% of the plate thickness (at 24 GHz, where feeds are light, when less than 1 mm is left under the head) mm-FeedLab suggests the flat countersunk head;
- "the feed flare overhangs the screws: an L-shaped hex key is needed";
- "square base widened to keep holes and counterbores inside".

**Holes on hover.** Hovering a hole of the plate or the feed shows a box with the type of hole (**Waveguide flange hole**, **Plate → feed fixing hole**, **Alignment pin hole**), the diameter, the screw and the counterbore or countersink, for example «Ø 3.2 mm through · screw M3 · counterbore Ø 6.5 mm, depth 3.1 mm». **Threaded holes** are drawn with the true thread, coloured as in the detail (orange = waveguide flange, magenta = plate → feed), and the box gives thread, pitch, tap drill and depth: «Threaded M3, pitch 0.5 mm» or «Threaded 4-40 UNC, pitch 40 threads per inch (0.635 mm)». Sizes are in mm; with UNC screws inches too, in brackets. The feed view shows the whole feed, turned with the drilled base up. Over these 3D views the **mouse wheel scrolls the page** and does not zoom: dragging rotates the view freely in every direction, past the poles too; zoom with the 🔍+ / 🔍− buttons of the chart toolbar; 🏠 goes back to the whole part.

### 13.4 🔍 3D detail of the plate – feed coupling

![3D detail: flange, plate and feed base cut through the holes]({IMG}/s45_mount_detail.jpg)

Below the 3D views, mm-FeedLab assembles **external waveguide flange, plate and feed base** and **cuts them through the holes**, so you look inside the stack as in a workshop section. The **threads** of holes and screws are drawn **with their true pitch**:

- in **orange** (**grey** screws) the threads of the screws fixing feed and plate to the **external waveguide**;
- in **magenta** (**purple** screws) those of the screws holding the **plate on the feed**;
- the **dashed axes** of the holes cross every part: a hole that does not line up shows at once.

| Control | What it does |
|---|---|
| **Section** | **Cut-away: flange holes + plate → feed screws or pins** (two cuts at once), **Section through the flange holes**, **Section through the plate → feed screws or the pins**, or **No section (whole parts)** |
| **Screws and pins** | shows or hides screws and pins; turned off, the internal threads of the holes show |
| **Waveguide flange** | shows or hides the flange of the external waveguide |
| **Parts apart (exploded, mm)** | 0–20 mm: moves the parts apart along the axis |
| **Point of view** | **From above** or **From below (waveguide side: plate counterbores)** |
| **See-through parts** | on by default: waveguide flange, plate and feed base become semi-transparent, screws, threads and pins stay solid with the legend colours (silver pins) |

There are two views side by side: the **Cut-away** on the left, **Feed + plate assembled, whole** on the right, the complete feed mounted on plate and waveguide flange, not cut. They share the view direction and height, each at 90% of its frame; the controls apply to both, transparency only to the cut-away. The stretch of feed above the base and of waveguide below the flange are longer, so the assembly reads better.

![View from below, waveguide side: the plate counterbores]({IMG}/s46_mount_detail_below.jpg)

The **From below (waveguide side)** view looks at the stack from the WR waveguide side: you see the plate **counterbores** and the screw heads. The plate is mounted as in the drawing, with **counterbores and λ/4 aperture on the waveguide side**; screws and threads no longer flicker when you rotate the view, and every 3D view starts with the camera further away (even more in the exploded view), so you see the whole part. In any case the view rotates by dragging with the mouse; the wheel scrolls the page; zoom with the 🔍+ / 🔍− buttons of the chart toolbar.

![Hole check: flange, plate and feed base compared hole by hole]({IMG}/s47_mount_holes.jpg)

Below, the **hole table** compares flange, plate and base **hole by hole**: position, kind of hole, screw and result. When everything matches it says "The *n* holes line up in waveguide flange, plate and feed base (largest offset … mm) and every screw fits its through holes"; otherwise **Holes to check** with the reason (hole missing in a part, through hole too narrow for the screw). With a scheme without holes the table does not appear.

### 13.5 🛠️ Mechanical feasibility: ready for production?

![«Ready for production» check with the result of each item]({IMG}/s53_mount_check.jpg)

The check is at the top of the **📦 Project outputs** tab (§17.1). The **🛠️ Check mechanical feasibility** button opens the **🛠️ Mechanical feasibility: ready for production?** box: once open it follows every change until you press **Hide**. The box tells you at a glance whether plate and feed can go to the workshop as they are. The same check is on an extra page of the **assembly PDF**.

- **Green, «Ready for production»**: every item is fine.
- **Yellow, «Can be produced, with warnings»**: it can be built, but something needs a look.
- **Red, «Not ready yet»**: at least one problem prevents assembly; for each one mm-FeedLab says how to fix it.

| Item | What it checks | Threshold |
|---|---|---|
| Holes aligned | every hole lines up in waveguide flange, plate and feed base | offset ≤ 0.01 mm |
| Clearance holes | every clearance hole is wider than its screw | clearance ≥ 0.05 mm |
| Threads and tap drills | thread and tap drill match the chosen screw | — |
| Screw length | a commercial length exists with thread engagement ≥ 1 × d and the tip does not come out | — |
| Blind holes | metal remains below the bottom of a blind hole | ≥ 0.8 mm |
| Screw heads | the heads sit in the counterbore and clear of the feed body | — |
| Minimum walls | metal between hole and edge and between two holes | ≥ 0.8 mm from the edge, ≥ 0.6 mm between holes |
| Counterbores | counterbore depth compared with the plate thickness | < 70 % (at 24 GHz: at least 1 mm under the head) |
| RF interior | the holes do not touch the WR aperture or the circular waveguide | ≥ 0.6 mm from the WR aperture, ≥ 0.8 mm from the circular waveguide |

Each item also says what it measured: in mm, with inches in brackets when the screws are UNC.

### 13.6 💶 What does it cost to make? Price ESTIMATE and quote

The box is at the bottom of the **📦 Project outputs** tab, below the documents; it appears once the waveguide is chosen in the sidebar. It estimates what it costs to have the **feed** and the **λ/4 plate** machined. mm-FeedLab computes the estimate from the 3D model (volume, surfaces, holes, material and the general tolerance of the drawing), without contacting any service. The table gives one indicative figure per part and the **total feed + plate**, for **Asia**, **Europe** and **USA**, with **1 piece** and **10 pieces (each)**.

> **It is only an ESTIMATE**, not a quote: the real price comes from the workshop when you upload the package. VAT and shipping excluded.

With tight tolerances (±0.02 mm or less) mm-FeedLab reminds you to write them in the request and check that the quote confirms them; silver or gold plating is estimated separately. There is no estimate for 3D-printed parts: choose a metal in the sidebar.

**📦 Prepare the package (STEP + PDF)** builds a ZIP with the STEP files of feed and plate for the whole machining and the two PDFs for the tapped holes; then **⬇️ Download the package (ZIP)**. If you change the design, prepare the package again. The **🌍 Online CNC workshops** box lists online services, grouped by region, where you upload the files and the price appears on the website. mm-FeedLab sends no file and has no business agreement with these services.

### 13.7 🖨️ LNB holder ring (round feeds at 10 and 24 GHz)

The **🖨️ LNB holder ring** tab (before ℹ️ Credits) draws a 3D-printed adapter ring that closes around the neck of the feed, so the feed is clamped in the dish's LNB holder like an ordinary LNB. The tab is there only at **10 and 24 GHz**: from 47 GHz up it is hidden. It works with feeds that have a round neck; with rectangular or diagonal horns it says that a round neck is needed.

![The 🖨️ LNB holder ring tab with outer diameter, height and closing screws]({IMG}/s54_lnb_ring.jpg)

- At the top mm-FeedLab shows the **neck diameter** and the longest free stretch (away from the connectors).
- **Outer diameter of the ring (mm)**: the collar of the LNB holder, **40 mm** on satellite (Ku) dishes; measure it with a caliper if yours is different. **Height of the ring (mm)**: how long the collar is along the feed, usually 20–30 mm (default 25 mm). The **inner diameter** is the feed neck and is not set.
- The ring **opens**: two halves that close on the neck with **2 socket head screws** (ISO 4762) and **2 nuts** (ISO 4032), one on each side; a gap is left between the halves, and tightening the screws clamps the ring on the neck. If the wall is too thin for the nut, the screw is driven straight into the plastic; if it is too thin for screws, the two halves are plain and the LNB holder's clamp holds them closed.
- If the free neck is shorter than the ring, mm-FeedLab says **how many mm longer to make the neck** of the feed (input guide, 📐 Feed design tab).
- The **3D** shows the ring on the neck, also open (**Show the ring open**). On the dish you slide it along the neck until the feed's phase centre is at the focus.

![The ring on the feed neck in 3D]({IMG}/s55_lnb_ring_3d.jpg)

- **🧊 Make STEP** (the two halves closed, for CAD) and **🖨️ Make STL** (the two halves lying flat on the bed, ready for the slicer, no supports), then **Download .stp** / **Download .stl**.
- The **🧵 Which material: PETG, ABS or PLA?** box explains the choice: for a ring outdoors, in the sun, **PETG** is recommended.

## 14. 🔲 WR plate

![Plate: polarisation, steps and plate optimised together with the feed]({IMG}/mm_plate.jpg)

The **plate** connects the feed's circular waveguide to the rectangular WR waveguide. In its classic form it is a rectangular window a quarter wave long (OE2IGL design guide, HB9PZK corrections). The orientation of the WR sets the polarisation: the E field is parallel to the short side *b*.

### 14.1 The fields

| Field | Meaning |
|---|---|
| **Polarisation** | Vertical / Horizontal: rotates windows and holes by 90° |
| **Feed circular waveguide Ø** | input diameter of the feed, proposed from the design |
| **Aperture corner radius** | cutter radius in the corners; mm-FeedLab compensates the width (with R2.00 on WR-42 the aperture is 9.50 × 6.21 mm). It never goes below the smallest cutter of the band (§22.5) |
| **Optimised version (b and thickness corrected with openEMS)** | the corrections of the formula plate; recommended |
| **Number of steps** | **1** = the classic λ/4 plate; **2** or **3** = stepped transformer (§14.3) |
| **Machining** | with 2 steps: **one piece milled from both sides** or **two stacked plates**; with 3 steps always three stacked plates |
| **Use the plate optimised with the feed (openEMS)** | appears when an optimisation together with the feed exists for this feed, band and waveguide (§14.2); on by default |

**Results** with 1 step: aperture a × b, **λ/4 thickness** with its critical tolerance (WR-42: ±0.087 mm) and intermediate impedance Z0. With 2 or 3 steps a table (§14.3). The holes come from the **Assembly** tab (a note recalls the chosen scheme).

### 14.2 Plate optimised together with the feed (total S11)

The formula plate is computed for a **perfectly matched** feed: it matches the WR to an ideal circular waveguide. But behind it there is the feed, which reflects on its own (typical S11 from −15 to −25 dB), and that reflection stays. mm-FeedLab instead treats **plate and feed as a single system**: openEMS simulates WR waveguide + plate + feed, then corrects the plate (aperture *a* and thickness; with 2 or 3 steps *a* and depth of every step) until the plate's reflection **cancels** the feed's and the **total S11** at f0 falls below **−40 dB**. It usually takes 5 to 7 simulations, at most 10. The pattern and the efficiency on the dish do not change: only the match seen from the WR does.

How to do it:

1. Open the 🔲 WR plate tab once, so the formula plate is ready.
2. In **🖥️ Full-wave openEMS → ② New analysis** choose **Analysis type → Plate optimised with the feed** and start it (100 cells/λ; §16.3).
3. When it has finished, go back to 🔲 WR plate: the **Use the plate optimised with the feed (openEMS)** box is ticked and a green box says, for example, «**Plate optimised with the feed (openEMS, 100 cells/λ, 5 simulations):** total S11 at 24.048 GHz **−46.4 dB** instead of −23.7 dB with the formula plate (aperture a 11.049 → 9.761 mm, thickness 3.166 → 3.198 mm)».

From then on PDF drawing, STEP, CNC files, Monte Carlo (§9.7) and report use the optimised plate. Unticking the box goes back to the formula plate. Without an optimisation the tab reminds you where to start it.

| openEMS check at 100 cells/λ | Formula plate | Plate optimised together with the feed |
|---|---|---|
| Pickett-Potter 24.048 GHz, WR-42 | S11 −23.7 dB | **−46.4 dB** |
| Skobelev 10.368 GHz, WR-90 | S11 −22.5 dB | **−42.2 dB** |
| VE4MA 10.368 GHz, WR-90 | S11 −15.4 dB | **−56.1 dB** |

The checks on the bands from 47 to 241 GHz are in the file `fdtd/RISULTATI_piastrina_feed.md` of the repository.

#### Plate corrected from the measured S11

Once the plate is built, the measurement says what is really left. In the 🔲 WR plate tab, below the green box, open **📡 Correct the plate from the measured S11** (with 1 step, after the optimisation together with the feed):

1. Mount the feed with the plate shown and calibrate the VNA at the WR flange.
2. Measure the complex S11 (magnitude **and phase**) and save it as Touchstone .s1p (or .s2p).
3. Load the file and enter aperture *a* and thickness of the measured plate: mm-FeedLab computes the **new aperture** and the **new thickness** that cancel S11 at f0, with the sensitivity found by openEMS in the plate + feed job (at least 3 simulations). A chart and a table compare measurement and prediction at f0, ±0.5 % and ±2 %; a large correction is limited to 15 %.
4. **Use this plate (pass 1)**: drawing, STEP and CNC files use the corrected plate, saved in the project. Mill, measure again and repeat: every pass also corrects machining and assembly errors.

A CSV or a file with dB only is not enough: the phase is needed.

### 14.3 1, 2 or 3-step transformer

![3-step plate: table of the steps and enlarged windows]({IMG}/mm_plate_steps.jpg)

With **2 or 3 steps** the plate becomes a transformer: two or three rectangular windows one after the other, each about λg/4 long, from the WR to the feed's circular waveguide. More steps **widen the band** and make **every dimension less critical**: useful above all at 122, 134 and 241 GHz, where a depth 10 µm off matters. The impedances follow a binomial scale from the TE10 impedance of the WR to the TE11 impedance of the circular guide; with 1 step the result is the usual λ/4 plate. The plate keeps the same position, the same flange outline, the same holes and the same pins; the polarisation is set by the orientation of the windows.

The table of the steps gives for each one **a**, **b**, the corner radius **R**, the **depth** with its tolerance and the **side** it is milled from (WR or feed) or the plate it belongs to. Below: the total thickness of the windows and the smallest cutter for the band (for example «Ø0.2 mm (R0.10 in the corners)» at 241 GHz).

| Steps | Machining | How it is made |
|---|---|---|
| 1 | one plate | the classic λ/4 window |
| 2 | **one piece milled from both sides** | step 1 milled from the WR side, step 2 from the feed side: a single part, no extra joint |
| 2 | **two stacked plates** | one window per plate, centred on the flange pins |
| 3 | **three stacked plates** | the windows do not fit one inside the other, so they cannot be milled as steps from one side: three plates centred on the pins |

mm-FeedLab checks that it can be machined: smallest cutter per band, depth at most 4 times the cutter diameter, minimum thickness of stacked plates, tolerance of the depths (±0.005 mm above 200 GHz). Warnings appear only when something cannot be made.

The optimisation together with the feed (§14.2) also works with steps: with *n* steps openEMS looks for a null S11 at *n* frequencies over f0 ± 2 %, correcting *a* and depth of every step.

![Steps in 3D: centre of the plate, enlarged and cut open by a quarter]({IMG}/mm_plate_3d.jpg)

**Steps in 3D.** Below the table, the **Step windows, enlarged** view shows the windows on top of each other (grey dashes: Ø of the feed's circular guide; blue dots: WR waveguide) and the 3D view **Steps in 3D** the centre of the plate, enlarged and cut open by a quarter to show the steps: WR side at the top, feed side at the bottom. With stacked plates the **Exploded (mm)** slider moves them apart (the one-piece plate stays whole). Next to it, the whole plate with the enlarged area in red.

### 14.4 Centring step (from 47 GHz)

With round flanges (WR-22 down to WR-3), under **Number of steps** there is the box **Centring step on the waveguide side (Ø… mm, contact boss of the … flange)**: on the waveguide side the plate gets a round step that fits into the contact boss of the flange and centres it. The diameter is fixed by the flange: **12.70 mm** with the UG-383 (WR-22, WR-19), **9.53 mm** with the UG-385/387 and IEEE 1785.2 (WR-15 down to WR-3). At 24 and 10 GHz, with square flanges, the box is not there.

With the box ticked, **Step height (mm)** appears, from 0.05 to 5.00 mm in steps of 0.05 (0.50 to start).

- The window goes through the step: its length is **disc + step**, and that is the length mm-FeedLab optimises together with the feed (§14.2).
- The **Plate thickness** in Assembly (§13) becomes the thickness of the disc. If the disc ends up too thin (it happens at 241 GHz), mm-FeedLab keeps it at the minimum thickness for the band and adds the pocket on the feed side.
- The caption sums up the sizes: step Ø and height, disc thickness and total window length (disc + step).
- The step appears in the 3D view, in the STEP/STL, in the PDF drawing (purple circle and section), in the DXF for the mill (layer `STEP_WR_SIDE`) and in the G-code, where the ring is milled before the holes (§17.6).

### 14.5 Views, PDF and STEP

![Front view with the holes coloured by function and 3D view]({IMG}/s27_plate_views.jpg)

The **front view** colours the holes by function: **black** = waveguide flange holes, **magenta** = plate fixing (counterbore or countersink), **grey** = alignment pins. Next to it, the plate in 3D.

- **📄 Plate PDF drawing**: dimensioned workshop drawing with outer size and half size, hole positions, aperture, radii, hole callouts grouped by function (**WAVEGUIDE FLANGE**, **PLATE FIXING**, **ALIGNMENT PINS**) and a hole table with coordinates and tolerances. With steps also the **table of the steps**, the **detail of the windows** and a **section along b**.
- **🧊 Plate STEP**: the solid for CAD/CAM; with stacked plates one solid per plate.

## 15. 📄 Drawing & STEP

![Drawing & STEP: dimensioned PDF, STEP, STL]({IMG}/s28_drawing.jpg)

### 15.1 Drawing and models

| Field / button | Meaning |
|---|---|
| **Material** | written in the title block (proposed: chosen material + "inside polished Ra ≤ …") |
| **Title** | short title of the drawing (e.g. "Dual-Flare 24 GHz") |
| **General machining tolerance ±** | default: the recommended value for the band (§22.2); written in the feed and plate PDFs together with the hole tolerances |
| **File name** | name of the downloaded files, editable |
| **📄 Create PDF** | A4 drawing: dimensioned section, table of dimensions (mm and λ), title block; **sheet 2** = drilled flange; table of critical tolerances if you added it from the Laboratory (§9.6). A preview appears below the buttons |
| **🧊 Create STEP** | solid for CAD/CAM (threads at the tap-drill Ø) |
| **🖨️ Create STL** | for 3D printing |
| **🧾 JSON parameters** | every dimension and setting of the feed |

A green line confirms the active **base drilling** ("Base drilling active for the WR-42 flange …: 4 holes in the PDF, STEP and STL"); if the base has no holes, a notice points to the Assembly tab.

**Hole tolerances in the drawings:** ISO 6H threads · H7 dowel holes (m6 pins) · clearance holes +0.1/0 · counterbores +0.2/0.

### 15.2 Scripts for full-wave simulators (openEMS, CST)

![openEMS script and CST macro]({IMG}/s29_scripts.jpg)

For those who have openEMS or CST Studio Suite on another PC: the designed feed, alone with a TE11 waveguide port or with the λ/4 plate and the WR waveguide with a TE10 port, open boundaries and far-field monitors, ready to simulate. Each ZIP contains the instructions (README).

| Field | Meaning |
|---|---|
| **Band ± %** | 2–25 %, default 10 % |
| **Cells per λ** | mesh density in the feed; preset per band (§16.3) |
| **Pattern frequencies** | 1, 3, 5 or 7 |
| **openEMS estimate** | millions of cells, RAM and run time on a typical desktop PC |
| **Include λ/4 plate + WR waveguide (complete assembly)** | for the openEMS script and the CST macro: WR waveguide with flange and a TE10 port at its back + plate + base + feed (§16.3); the README says which model it contains |
| **Also include the dish (CST, STEP and STL only)** | optional, off by default: the prime-focus dish from the sidebar, as a part of its own, with its focus on the feed's phase centre (on the aperture plane before the simulation). In CST it is a separate component: to simulate the feed alone, exclude it with one click |
| **⬇️ openEMS script (.zip)** | stand-alone Python script (mm-FeedLab not needed): `python -u sim_<feed>.py`, then load `results.json` in the 🖥️ Full-wave openEMS tab → ④ Results |
| **⬇️ CST macro + STEP (.zip)** | VBA macro: in an empty CST project, *Home → Macros → Run Macro*. It builds the model in the History List; you start the solver. The ZIP also holds the assembly as one STEP file (named parts: feed, plate, WR waveguide, port, dish), one STL file per part in the `stl/` folder (for FEKO and other surface solvers) and `PORTA_PORT.txt` with the coordinates of port, axis and parts |

**Assembly coordinates.** Units mm, feed axis = z with the aperture towards +z, feed base face at z = 0, plate from −T to 0, WR waveguide behind it. The port is on the lowest plane of the model, normal +z, with the E field along x (waveguide broad wall along y); the real vertical or horizontal polarisation only rotates the whole assembly about z. The macro's Zmin boundary is "open" (no added space), so the port stays on the boundary of the computational domain. For S11 at the flange, move the port's reference plane by the distance written in `PORTA_PORT.txt`: the magnitude of S11 does not change.

**Dish in CST.** With the dish the domain becomes huge for the time-domain solver (hundreds of wavelengths of air): use the **Integral Equation Solver**, which meshes only the metal surfaces. With large files or with the integral solver the results can differ a little from the time-domain solver: check the surface mesh at the rim of the feed's mouth and in the plate's windows.

## 16. 🖥️ Full-wave openEMS

### 16.0 openEMS is optional, but recommended: why check the feed

**openEMS is optional, but recommended.** The program works fully without it: design, drawings, 3D and production files come from the fast model. openEMS adds the check of the real part, and that is the check worth doing before you build the feed.

**The fast model** (mode matching) computes a feed in a few seconds: that is why it is the tool to explore, compare feeds and choose the dimensions. To be that fast it simplifies the part:

- perfectly conducting walls, cones represented as a staircase of small steps;
- the feed mouth treated as the entrance into a much larger waveguide: edges, wall thickness and outer surface are not there;
- chokes, rings and cups around the mouth (VE4MA, Chaparral, coffee-can) are only approximated;
- the transition from the rectangular WR waveguide to the circular waveguide (λ/4 plate) is not part of the model.

**openEMS** is a full electromagnetic simulation (FDTD) of the part as it will be built, with a mesh of **100 cells per wavelength**. It accounts for everything the fast model simplifies:

- the reactances of steps and discontinuities, which shift the match;
- the edges of the mouth, the outer wall, the chokes and the flange;
- the whole **WR waveguide + λ/4 plate + feed** with the real TE10 port, i.e. the S11 you will measure on the bench;
- the pattern and the efficiency on the dish computed from the real field.

**What it changes in practice.** A plate sized with the formula matches the WR to an ideal circular waveguide, but behind it there is the feed, which reflects on its own. Optimising the plate *together* with the feed in openEMS brings the total S11 at f0 much lower (examples verified at 100 cells/λ):

| Feed | Plate from the formula | Plate optimised with the feed |
|---|---|---|
| Pickett-Potter 24 GHz, WR-42 | −23.7 dB | −46.4 dB |
| Skobelev 10 GHz, WR-90 | −22.5 dB | −42.2 dB |
| VE4MA 10 GHz, WR-90 | −15.4 dB | −56.1 dB |

The pattern and the efficiency do not change: only the match seen from the waveguide does. Conversely, a simplified model of the plate (transmission line) promised −80 dB and openEMS found −8.8 dB: this is why the final dimensions are always checked with openEMS.

**When to use it.** Use the fast model to choose the feed and its dimensions; then check the final design with openEMS before having it made. A simulation takes from a few minutes to a few hours and runs in the background; openEMS is free and the openEMS tab installs it with the guided procedure.

![Full-wave openEMS: installation]({IMG}/s30_openems.jpg)

### 16.1 The five sub-tabs

| Sub-tab | What it does |
|---|---|
| **① openEMS installation** | guided installation, Python bindings, version check |
| **② New analysis** | single simulation, mesh convergence, parameter sweep |
| **③ Simulations** | running and finished simulations |
| **④ Results** | analysis and comparison of the results |
| **⑤ Space mapping** | openEMS corrects the fast model |

### 16.2 ① openEMS installation

- **Status**: "openEMS found in …" with version and origin, and "Working Python bindings: openEMS …, CSXCAD … · Python …". If the bindings do not import, **Install the Python bindings into mm-FeedLab** installs the wheels shipped with openEMS.
- **Python version check.** openEMS Python wheels exist only for certain 64-bit Python versions. mm-FeedLab compares its own Python with the wheels shipped and says plainly what to do: Python too old or too new, 32-bit, a version without wheels, or everything fine; it also lists the suitable Python installations already on the PC. No more useless installations.
- **Guided installation** (Windows): **Installation folder** (in the user folder, no administrator rights), source **Download from GitHub** (with **🔎 Show the latest available version**), **Zip already downloaded** (path of the `openEMS_win…zip`) or **Existing folder** (**Use this folder** with the folder containing `openEMS.exe`). **Run the test simulation at the end** checks that everything works. **⬇️ Install openEMS** starts the procedure: progress bar, MB downloaded, **Details** with the log, **Retry** on error. mm-FeedLab sets `OPENEMS_INSTALL_PATH` and the bindings by itself.
- On **Linux/macOS** install openEMS from the package manager or build it, then point to the folder.
- **New versions**: once a day mm-FeedLab checks whether a newer openEMS has been released and shows the download link. If the installed version is **too old** (the circular-waveguide port `AddCircWaveGuidePort` is missing) start and preview are blocked and **⬆️ Update openEMS to the latest version** updates it with the guided procedure.

### 16.3 ② New analysis

![New analysis: type, band, mesh and estimate]({IMG}/s31_openems_new.jpg)

At the top, the line with the **feed** to be simulated: type, frequency, aperture Ø and length, with the dimensions from Feed design and Laboratory.

| Field | Meaning |
|---|---|
| **Analysis type** | **Single simulation** · **Mesh convergence** (the same geometry at several mesh densities) · **Parameter sweep** (one dimension varied: **Parameter**, **From**, **To**, **Values** 2–15) · **Plate optimised with the feed** (WR waveguide + plate + feed as a single system, §14.2) |
| **Band ± %** | 2–25 %, default 10 % |
| **Pattern frequencies** | 1, 3, 5 or 7 far-field frequencies |
| **End of simulation (energy −dB)** | 30, 40, 50, 60 dB: higher = more accurate and longer |
| **CPU threads (0 = all)** | how many cores to use |
| **Cells per λ** | mesh density in the feed. Preset per band and never below 100: **100 cells/λ from 24 to 241 GHz**, 150 at 10 GHz. In the convergence study you choose several values |
| **Full sphere at f0** | true directivity, radiated power, symmetry check |
| **Save the E field (ParaView)** | to look at the field with ParaView |
| **Air around the feed (λ)** | 0.25–1 λ, default 0.5 |
| **Label (optional)** | for example "DRI-FEED_v1": it appears in the name of every simulation, with the analysis type and the cells per λ |
| **Cells per λ in air** | 10–60 or "as in the feed", default 20: outside the feed the mesh widens gradually; the feed dimensions keep full resolution, RAM and time drop a lot |
| **Mesh grading (ratio of neighbouring cells)** | 1.2–1.5 (default 1.4): lower = smoother transition, more cells |
| **Symmetry** | **full model** · **half model (PEC wall x = 0)** — same result within 0.1 efficiency points, half the RAM and time · **quarter model (PEC + PMC, approximate)** — a quarter of the RAM and time, about half a point of difference |
| **Include λ/4 plate + WR waveguide (complete assembly)** | off by default: see below |

**Complete assembly: WR waveguide + plate + feed.** With the check box **Include λ/4 plate + WR waveguide (complete assembly)** openEMS simulates the whole stack instead of the feed alone: a length of **rectangular WR waveguide** (for example WR-90) with its **TE10** port, the **λ/4 plate** designed in the 🔲 WR plate tab (aperture with rounded corners, plus the pocket on the feed side if the plate is thicker), the **feed base** and the **feed**. The **S11** is the one seen from the WR waveguide, as you would measure it on the assembled part.

![Complete-assembly check box with the plate data]({IMG}/s48_openems_plate.jpg)

- The check box is enabled only when the plate is designed: just open the 🔲 WR plate tab **once**. When it is on, the waveguide, aperture, λ/4 thickness and circular-guide Ø of the plate used are shown below it.
- It works with the **full, half and quarter model**. In the model the waveguide is turned so that the E field lies along x as in the feed; the real vertical or horizontal polarisation only rotates the whole assembly.
- The name of every simulation carries **«WR-xx + λ/4»**, so in ③ Simulations and ④ Results it stands apart from the feed alone.
- The same option is in the exported **openEMS scripts** (§15.2): the README in the zip says which model it contains.
- The same option is in the exported **CST macro** (§15.2). The **fast simulator** (mode matching) keeps the feed alone.
- The feature came from a request by **Alex HB9DRI**.

**Plate optimised with the feed.** With this analysis type mm-FeedLab runs a series of simulations of the complete assembly (usually 5–7, at most 10): each one corrects the plate starting from the previous one (Newton and Broyden steps on the complex S11 at f0), until the total S11 falls below −40 dB. The name of the simulations reads «WR-xx + λ/4 optimised with the feed». The plate found appears by itself in the 🔲 WR plate tab (§14.2).

**Plate from a STEP file.** For the complete assembly the **Plate** choice offers **designed by mm-FeedLab (🔲 WR plate tab)** or **imported from a STEP file**: with **Import the plate's STEP file** you compare your plate with the one mm-FeedLab sizes together with the feed. mm-FeedLab reads its a × b window, radius and length (also with several steps) and reports a boss or an off-centre window.

**The mesh on the millimetre-wave bands (from 40 GHz).** Walls and flanges have fixed mechanical thicknesses: at 241 GHz they are several λ of solid metal, which need not be filled with cells. mm-FeedLab keeps **100 cells/λ in the air the field fills** (horn, aperture, chokes) and coarsens the mesh only inside solid walls, the flange and the plate outline; surfaces always stay grid lines. For example a Pickett-Potter at 241 GHz with WR-4 goes from 316 to 39 million cells with the same result. At 10 and 24 GHz the fine mesh stays on the whole feed.

**Long runs that resume.** A series of plate-optimisation simulations can last hours. If it stops (PC switched off, time limit of a server), the simulations already finished are saved and the series starts again from there, without redoing them.


![Estimate of cells, RAM and run time, and start]({IMG}/s32_openems_new2.jpg)

The **table** below shows for every simulation the **cells (M)**, **RAM** and **estimated time**, and is updated at every change. The time estimate is **calibrated** on the simulations already completed on that PC. Grid lines always sit on every edge of the feed: radii and lengths are exact; with few cells per λ the shape of slots and sloping walls is lost. The **geometry preview** shows the model openEMS will see (and, if something is wrong, the error and the full log). Then start the simulation, or download the **script** to run it on another PC.
Next to the start button there is **➕ Add to queue**: the variant does not start at once, it goes into the queue of ③ Simulations together with the others you add, and the queue is then started now or at a chosen time (§16.4).

### 16.4 ③ Simulations

List of the simulations with their status (queued, running, completed, error, stopped, interrupted), progress and last lines of the log. For each one: **⏹️ Stop** (asks for confirmation), **📂 Open folder**, **🗑️ Delete**, **📊 View results**. While a simulation runs or waits in the queue, a bar at the top of ② and ③ shows it with its own **⏹️ Stop**, and the sidebar **Band** menu (with «Other frequency» and «Start again from the Guided procedure») is locked: the frequency cannot change halfway through a simulation; it unlocks by itself when the simulation ends. After an openEMS update its Python bindings are repaired by themselves, once per session. **🔄 Refresh status** reads everything again; a simulation is called "interrupted" only if its log has not moved for at least 3 minutes.

**Queue of simulations.** In **② New analysis** the **➕ Add to queue** button does not start the simulation: it puts it in the queue, with a short name (V1, V2…). Change feed, dimensions or settings and add again. At the top of ③ appears **📋 Queue to start** with the variants in order: the **↑** and **↓** arrows move them, **🗑️** removes one, **🗑️ Empty the queue** removes them all. Under **When it starts** choose **Now** or **At a chosen time** (23:00 proposed) with the **Start time**; mm-FeedLab gives the estimated duration and the time the queue ends. **▶️ Start the queue** runs the variants one after the other in the background, never two openEMS at once: if a simulation is already running, the queue starts when it ends. You may close the program, but the PC must stay on. A running queue shows «Queue of …» with the completed variants and **⏹️ Stop the queue**; with at least two finished variants, **📊 Compare the results** opens in ④ Results the comparison of all of them, with the short names and the columns of the dimensions that change.

### 16.5 ④ Results

- **Dish and receiver for the analysis**: type, D, f/D, elevation, LNA NF, zenith attenuation, surface RMS, line loss (the feed's ohmic losses are added by themselves).
- **…or upload a results.json** produced on another PC or by the exported script.
- **Simulations to analyse (more than one = comparison)**.
- Metrics: **efficiency on the dish**, **feed directivity**, **gain**, **G/T**, **phase centre** (+ = in front of the aperture), **HPBW**, **first sidelobe**; **S11** with the band below −15 and −20 dB and the minimum; **co-polar pattern** and cross-polar pattern at the chosen **Pattern frequency**; **phase referred to the phase centre**; **efficiency vs f/D** with the optimum; spillover, illumination, phase, antenna temperature, phase-centre shift over the band.
- **Download the report** (HTML) and **load the full-wave pattern** into the Simulation & S11 tab.
- **Convergence**: table with cells/λ, millions of cells and minutes; "Mesh converged" when between the two finest meshes D changes by less than 0.1 dB, η by less than 0.5 % and S11 by less than 2 dB.
- **Sweep**: the value with the **best G/T**.

### 16.6 ⑤ Space mapping

![Space mapping]({IMG}/s33_spacemap.jpg)

The **fast model** explores, **openEMS** checks a few candidates and the differences **correct** the fast model, which is optimised again. This repeats until the full-wave result stops improving. Every iteration is an openEMS simulation in the background.

| Field | Meaning |
|---|---|
| **Goal** | TX, RX or EME |
| **Dimensions to optimise** | as in the Laboratory |
| **Cells per λ** | mesh of the simulations |
| **Maximum openEMS simulations** | 2–8 |
| **Convergence: dimension change < (mm)** | it stops when the dimensions move less than this |
| **Maximum S11 (dB)** | constraint |
| **Advance automatically when a run ends** | with the tab open, mm-FeedLab checks every 10 s and starts the next candidate |

Available for open waveguide, W2IMU, Skobelev, Pickett-Potter. Each study has its own box with status, iterations and result.

## 17. 📦 Project outputs

![Project outputs: documents to generate]({IMG}/s34_output.jpg)

### 17.1 The documents

Choose which documents to generate (**✅ Select all** at the top ticks them all for the complete package), press **⚙️ Generate** and download the files one by one or all together with **⬇️ Download all (ZIP)**. Every document shows feed, band, dish and material at the top, and the mm-FeedLab version and UTC date at the bottom.

The tab follows the order of work: at the top **🛠️ Check mechanical feasibility** (§13.5), then the choice of documents and **⚙️ Generate**, at the bottom **💶 What does it cost to make?** (§13.6).

| Document | Content |
|---|---|
| **📄 Complete project report (PDF)** | cover with the main results, fast simulations, dish, feed drawing, plate, assembly, openEMS and table of all data |
| *Simulations* | |
| **📈 Fast simulations of the feed (PDF)** | gain, G/T, efficiencies, taper, S11, phase centre, Tsys and the use case; S11 over ±5 % of the band; E- and H-plane pattern with the dish rim |
| **🖥️ openEMS simulations of the feed (PDF)** | for every completed simulation of this feed and band: gain, G/T, efficiency, phase centre, beam, S11 and full-wave pattern |
| **📡 Dish: data and efficiency (PDF)** | dish data, opening angle, design f/D of the feed, illumination and efficiency breakdown |
| **🧪 Simulator scripts: openEMS + CST macro** | as in Drawing & STEP (§15.2) |
| *Mechanical drawings* | |
| **📐 Drawing of the feed (PDF)** | the dimensioned drawing of Drawing & STEP |
| **🔲 Drawing of the λ/4 plate (PDF)** | the dimensioned drawing of the plate (included once you have opened the 🔲 WR plate tab) |
| **🔩 Mounting of feed + plate (PDF)** | assembly scheme, screws, thicknesses and section |
| *Fabrication files* | |
| **🧊 3D model of the feed (STEP + STL)** | as in Drawing & STEP |
| **🧊 3D model of the plate (STEP + STL)** | the 3D .stp and .stl models of the plate (like the drawing, once you have opened the 🔲 WR plate tab) |
| *CNC machining* | (off by default, included in «Select all»; §17.6) |
| **🛠️ Feed profile for the lathe (DXF)** | half section of the feed in the lathe plane |
| **🛠️ Feed G-code for the lathe** | reference ISO/Fanuc finishing |
| **🛠️ λ/4 plate for the mill (DXF)** | the plate seen from the waveguide side, one layer per function |
| **🛠️ Plate G-code for the mill** | drilling, counterbores, pocketed windows and contour |
| **📋 Tools and tolerances sheet (TXT)** | tools, finishes and tolerances for the band |
| *Data* | |
| **📋 Table of all dimensions and data (PDF + CSV)** | every value entered or computed: design data, feed dimensions, plate, results, openEMS; the CSV opens in Excel or LibreOffice |
| **💾 Project file (.json)** | the whole project: data entered and results computed |

The use case of the simulations (elevation, NF, losses, surface, attenuation) is the one of the **Laboratory**; if you have not opened it, its default values apply.

**Output folder.** With **💾 Also save to the output folder** (on by default), **⚙️ Generate** also saves the files to a subfolder named after the chosen **file name**, inside mm-FeedLab's `output` folder; files with the same name are replaced. Before generating, the line **📁 Folder: …** shows the path; afterwards **💾 *n* files saved to: …** appears with the **📂 Open the folder** button. If you change the file name after generating, **💾 Save to the output folder** saves them to the new subfolder.

| Installation | Output folder |
|---|---|
| Windows, installer (in `%LOCALAPPDATA%\Programs\mm-FeedLab`) or portable zip | `<mm-FeedLab folder>\output` |
| Linux, AppImage | `output` next to the `.AppImage` file |
| Folder not writable (all-users install in Program Files, /opt…) | *Documents\mm-FeedLab\output*, with a note explaining it |

The `output` folder is left untouched by updates and by uninstalling.

![Output folder: path and Open the folder button]({IMG}/s52_output_folder.jpg)

### 17.2 The project file

The `.feedlab.json` file contains band, dish, feed, edited dimensions, material, illumination, thicknesses, waveguide, assembly, plate, Laboratory use case and **measurements** (§18), plus the computed results. Share it with other amateurs, attach it to a bug report and reopen it in mm-FeedLab.

### 17.3 Open a project file

![Open a project, public projects]({IMG}/s35_output2.jpg)

**📂 Open a project file**: upload a `.feedlab.json` in **mm-FeedLab project file (.json)** and press **📂 Open project**: everything comes back as you saved it.

**📁 Open from my feeds**: next to it, mm-FeedLab lists the `.feedlab.json` projects it saved in the output folder (§17.1), newest first, with date and time. Choose a project and press **📂 Open in mm-FeedLab**, with no file to look for. The three ways to open a project (file, my feeds, public repository) sit side by side in three columns; on narrow windows they wrap.

A project saved with a feed type that was removed from the list (for example a horn) does not open: mm-FeedLab says so with a message.

**The session starts clean.** Opening a project first removes everything from the project opened before: dimensions, wall and base thicknesses, plate, mounting, Lab use case, dish chosen in the wizard and drawings already generated. Fields missing or empty in the file go back to their automatic value; mounting, plate and Lab use case saved in the file return to their own fields. So two projects opened one after the other never mix.

### 17.4 Projects from the public repository

**🌐 Projects from the public repository** → **🌐 Show the projects** lists the ready-made projects in the `projects/` folder on GitHub (network needed). Choose a name and press **📂 Open in mm-FeedLab**, or open the **PDF drawing** and the **🧊 STEP model**. Newly published projects appear there without updating mm-FeedLab. Without network a message and the link to the folder appear.

### 17.5 📊 Compare projects

![📊 Compare projects: the open project and two f/D 0.4 projects at 24 GHz from the repository, best in green and worst in red]({IMG}/s41_compare.jpg)

![Below the table: overlaid E/H patterns, efficiency factors and S11 in band]({IMG}/s42_compare2.jpg)

At the bottom of the tab, the **📊 Compare projects** section puts two or more projects side by side:

- **Project files to compare**: upload one or more `.json` files at once;
- **Include the open project** (ticked by default);
- from the public-repository projects (§17.4): **📊 Add to the comparison**, and **🗑️ Remove from the comparison** to take them out.

At least two projects are needed. mm-FeedLab shows:

- a **table** with one column per project: feed, frequency, dish, material, source of the results, gain, G/T, aperture efficiency, spillover, illumination, phase, cross-pol, blockage, edge level, antenna temperature, S11 at f0, phase centre, ohmic losses. **The best value is green, the worst red** (on the rows where "higher" or "lower" is better);
- the **differences** of every project from the first (gain, G/T, efficiency, S11);
- the E (solid) and H (dashed) **patterns** overlaid, the **efficiency factors** as bars and the **S11 over the band** (if the file contains the sweep);
- **⬇️ Comparison table (CSV)**.

The comparison **recomputes nothing**: it uses the results saved in the files, so you can also compare projects made with other versions, other f/D or other dishes. For the f/D 0.4 projects of the repository the results are the openEMS ones saved in the file. It is the quickest way to choose between two feeds for the same dish, or to see what an optimisation gained.

### 17.6 🛠️ Files for the CNC: DXF, G-code and tools sheet

![Project outputs: the «CNC machining» group]({IMG}/mm_output_cnc.jpg)

In the **CNC machining** group of 📦 Project outputs five boxes, off by default and included in **✅ Select all**, add the workshop files to the documents. They are generated with **⚙️ Generate** together with PDF, STEP and STL (with the Italian interface the names are `_tornio`, `_piastrina_fresa`, `_cnc_consigli`), and go to the same output folder and the same ZIP.

| File | Content |
|---|---|
| `<name>_lathe.dxf` | half section of the feed in the lathe plane (x = axis, y = radius, mm), with the layers SECTION, BORE, OD, GROOVES, AXIS and the flange face with its holes |
| `<name>_lathe.nc` | ISO/Fanuc finishing (G18, X in diameter, G96/G99, **Z0 = aperture**): outside and bore, only where a normal tool reaches. Undercuts and face grooves (chokes, corrugations) are listed at the top of the program with the largest width of the grooving tool |
| `<name>_plate_mill.dxf` | the plate seen from the waveguide side, one layer per function: outline, windows, pocket on the feed side, through, tapped and dowel holes, counterbores |
| `<name>_plate_mill.nc` | centre drill, drills for each diameter (G83; mm and inch only on holes and screws), counterbores, pocketed windows with a cutter of Ø at most twice the corner radius, outline; a second set-up for the feed side. **XY0 = centre of the plate**, tool-centre paths. With steps: one program and one view per stacked plate, or the two sides of the one-piece plate |
| `<name>_cnc_advice.txt` | tools and tolerances for the band: general tolerance, window ±λg/200, roughness Ra from the skin depth, tool nose radius ≤ λ/60, boring bar and L/D ratio, reamer for straight guides; below Ø1.5 mm Swiss-type lathe or electroforming, wire EDM for tiny radii |

> **The G-code is a reference program.** It contains only the **finishing** and must always be checked in your machine's simulator, with your tools, zeros and offsets, before cutting the part. The texts inside the files are in English, in ASCII characters, because every numerical control reads them.

Rectangular horns have only the plate files. The plate of the CNC files is the one drilled in the 🔩 Assembly tab, with the steps and the plate optimised together with the feed if you chose them.

## 18. 🧪 Measurements vs simulation

Load the measurements made on the feed and on the station, or a pattern computed with another simulator: mm-FeedLab overlays them on the simulation of the same project (mode matching, or openEMS if you loaded a full-wave result) and gives a verdict of **good, fair or poor agreement**, with the **likely causes**. Each sub-tab has its own guide **📘 How to make the measurement**. The measurements are **saved in the project file** and restored when you reopen it.

![Measurements vs simulation: S11 / VSWR]({IMG}/s36_measure.jpg)

### 18.1 ① S11 / VSWR

| Field | Meaning |
|---|---|
| **S11 measurement file** | Touchstone `.s1p` / `.s2p` (RI, MA, DB formats; units Hz…GHz) or CSV frequency, dB (also with a decimal comma and positive return loss) |
| **Loss of uncalibrated cable and adapter, one way (dB)** | if the calibration does not reach the feed: mm-FeedLab corrects the measurement by twice this value |

Result: the measurement overlaid on the mode matching and on the loaded openEMS S11, with **RMS and mean deviation**, **S11 at f0**, **resonance shift** (if the minima fall within the band) and **band below −15 dB**.

### 18.2 ② Radiation pattern

![Measured radiation pattern]({IMG}/s37_measure_pattern.jpg)

Paste or upload the **angle; E; H** table (in dB or in linear power; the H column is optional). mm-FeedLab corrects the rotator zero, then compares the **−10 dB width**, the **asymmetry**, the **feed level at the dish rim** and the **RMS deviation** within the rim. With both planes it computes **spillover × illumination** from the measured patterns. It also shows the **minimum source-to-feed distance** for the far field (2D²/λ with the feed aperture).

### 18.3 ③ Sun and cold sky

![Sun noise and cold sky]({IMG}/s38_measure_sun.jpg)

**Station at the time of the measurement**: **elevation** of the cold sky and of the Sun, **preamplifier NF**, **loss between feed and preamplifier**, **ground or absorber temperature**, **zenith attenuation**, **dish surface rms error**.

**Measurements (dB)**: **ground/sky** (or absorber/sky) Y and **Sun noise**. The **solar flux** is entered at the operating frequency or interpolated from the RSTN values at 8.8 and 15.4 GHz (above 15.4 GHz it is extrapolated, with greater uncertainty).

Results:

- from the cold-sky Y: the **measured antenna temperature** compared with the simulated one, with the sensitivity to the NF ("with NF ± 0.2 dB the antenna temperature goes from … to … K": the real NF matters most);
- from the Sun noise: the **measured efficiency** compared with the expected one (feed at the phase centre, Ruze included), with the expected HPBW and temperatures.

### 18.4 How to read the verdict

Each sub-tab ends with "**…: good / fair / poor agreement**" and a list of likely causes: for example a shifted resonance usually points to a diameter out of tolerance, an asymmetric pattern to an off-centre feed or a misaligned rotator, a too-high antenna temperature to a preamplifier NF worse than the one entered.

### 18.5 ④ Pattern from CST / HFSS / GRASP

![④ Pattern from CST / HFSS / GRASP with a GRASP .cut file: imported pattern (solid) against mm-FeedLab (dashed)]({IMG}/s43_measure_cst.jpg)

![The «Imported file / mm-FeedLab / Difference» table]({IMG}/s44_measure_cst2.jpg)

This sub-tab imports a **pattern simulated with another program** and compares it with mm-FeedLab's on your dish.

**Pattern file (CST .txt, HFSS .csv/.ffd, GRASP .cut)**: the format is recognised from the content, not from the extension.

| Program | Accepted export |
|---|---|
| **CST Studio Suite** | *Farfield → Export → ASCII* (.txt): Abs/Phase columns of Theta and Phi, or Abs/Phase(Copol) (Ludwig-3), in dB or linear |
| **HFSS** | pattern report exported as .csv: dB(rETheta), dB(rEPhi), or dB(GainTotal)/dB(DirTotal); phase with ang_deg(rETheta)/ang_deg(rEPhi); one column per φ trace, or Phi [deg] and Theta [deg] columns |
| **HFSS** | far-field .ffd file (real and imaginary parts of Eθ and Eφ) |
| **TICRA GRASP** | .cut file with polar cuts (ICUT = 1) at φ = 0° and 90°, Eθ/Eφ components or Ludwig-3 co/cross |

**Feed polarised along y (swap the E and H planes)**: tick it if in your model the E field is along y.

mm-FeedLab shows the line "Read as …; angles up to …°; phase: yes/no", the chart with the **imported pattern** (solid lines) and the **mm-FeedLab simulation** (dashed) in the E and H planes with the dish rim, and the **Imported file / mm-FeedLab / Difference** table: −10 dB width (E and H), edge level (E and H), aperture efficiency, spillover, illumination, phase, cross-pol and phase centre (mm, + towards the dish). The efficiency is computed on the chosen dish with the same formulas as mm-FeedLab.

**Limits.** The feed is assumed polarised along x (E plane = φ 0°, H plane = φ 90°). Without the phase in the file the phase efficiency is 100 % and the phase centre is not computed. Beyond the largest exported angle the pattern is taken as −60 dB.

## 19. ℹ️ Credits

![Credits]({IMG}/s39_credits.jpg)

The tab shows author and version, the **table of the bands with the IEEE designation** (§1.6), the **licence** (GNU GPL v3 or later: you may redistribute and modify mm-FeedLab, publishing the source under the same licence and crediting the author), the **contributors and beta testers**, every **technical source** (W1GHZ, OE2IGL, Balanis, Kildal, Skobelev, Love, HB9PZK, WA6KBL and the others), the reference GitHub projects, the sources of the commercial **dish data** and the **software libraries** with their licences. mm-FeedLab is an independent re-implementation.

Whoever tests mm-FeedLab, reports bugs and shares measurements is credited here and in the `CONTRIBUTORS.md` file of the repository: among others HB9DRI, Luis CT1DMK, Barry VE4MA, **Bill KB2SA**, for the feed + dish in one model, G/T against elevation, the ANTC code and the tables, **Zdenek OK1DFC**, for feedback on the mechanical design of the feeds, and **Rainer DF5MO**, for testing the export for CST and FEKO and the λ/4 plate.

### 19.1 💙 Support mm-FeedLab

At the top of Credits there is the light-blue **💙 Support mm-FeedLab** box: «mm-FeedLab is the result of hundreds of hours of design and development. If you use it and find it useful, please consider a small donation towards its continued development. mm-FeedLab will be grateful!» Below, with "Choose a level, then press the button:", there are six little feeds, each coloured in the metal of its level: **Aluminium €5**, **Brass €10**, **Copper €20**, **Silver €50**, **Gold €100** and **Platinum**, which is any amount (selected when the window opens). Press the button under a feed to choose that level: the chosen feed has a blue frame. The large **💳 Donate with PayPal** button shows the chosen level and opens IZ0JNY's **PayPal.me** page (paypal.me/IZ0JNY) in the browser with that amount in euros (with Platinum you type the amount yourself). The same levels are at the bottom of the download page on GitHub.

## 20. Complete example: 24 GHz EME feed for a 2.4 m offset dish

A summary in 11 steps; the same work, screen by screen, is in the tutorial of chapter 26.

1. **Sidebar:** Band **24.048 GHz**, material **Brass silver-plated** (instead of the Aluminium 6082/6061 T6 offered at start-up; Brass CuZn39Pb3 is fine too), waveguide **WR-42**, base **Square** or **Circular**.
2. **Guided procedure:** catalogue → **Channel Master** → **Type 243 2.4 m**; goal **Maximum G/T**; illumination **Automatic** or for example 12 dB; **🔎 Find the best feed** → **Dual-Flare** → **➡️ Use this feed**.
3. **Feed design:** check "Designed for f/D …"; automatic base thickness; **Apply changes** after every change.
4. **Laboratory:** goal **EME**, LNA NF and line loss; read **Tsys** and Δ S/N; **🎲 Analyse tolerances** at ±0.1 mm; if you like, **🤖 Automatic optimisation** with S11 ≤ −20 dB.
5. **Simulation & S11:** S11 < −20 dB over the band; compare the **−10 dB angle** with the dish opening; η and phase centre.
6. **Assembly:** scheme **Plate screwed to the feed base with counterbored screws (waveguide screwed into the plate)**: M3 6H in the plate, 4 M2.5 socket-head screws at 9.00 mm; in Advanced set the outer size (for example 27.86 mm, R2) if you like.
7. **WR plate:** aperture corner radius **2.00** (your cutter); **📄 Plate PDF drawing** and **🧊 Plate STEP**.
8. **Drawing & STEP:** general tolerance ±0.1 mm; **📄 Create PDF** (feed + drilled flange) and **🧊 Create STEP**.
9. **Full-wave openEMS:** a **Single simulation** at 100 cells/λ with the **half model**: confirm S11 and efficiency before cutting metal.
10. **Project outputs:** **📄 Complete project report** + **💾 Project file** → **⬇️ Download all (ZIP)**.
11. **Once the part is built:** in **🧪 Measurements vs simulation** load the measured S11 and the Sun noise.

## 21. Practical tips

- **The phase centre goes at the focus.** mm-FeedLab gives it relative to the aperture: measure the feed position from there, not from the flange.
- **Offset dishes** behave like a prime-focus dish with a larger equivalent f/D: that is what mm-FeedLab uses throughout.
- **For EME and RX** illuminate a little less (12–14 dB): you lose a few tenths of gain but gain a lot in antenna temperature.
- **Material and finish**: above 24 GHz silver plating or copper make a difference, above all in RX, and the **finish of the inside** weighs as much as the material: ask CNC services for a polished inside (Ra ≤ 0.8 µm) and look at **Inner finishes compared** (§10.5).
- **Plate**: always optimise it together with the feed with openEMS (§14.2); at 122, 134 and 241 GHz try 2 or 3 steps, which make the depths less critical.
- **Flanges**: at 241 GHz the flange offset can weigh more than the feed: look at the feed + plate + flange Monte Carlo (§9.7) before choosing standard or precision pins.
- **Short guide**: put the preamplifier as close as possible to the feed flange; at 241 GHz every centimetre of WR-4 shows in the G/T.
- **Tolerances**: before ordering the part, run the tolerance analysis and put in the drawing only the tight tolerances that are really needed.
- **openEMS**: start with the half or quarter model and the preset 100 cells/λ; use mesh convergence when the result has to be "the reference".
- **CNC**: mm-FeedLab's G-code is a starting point, not the final program: always simulate it on your machine (§17.6).

## 22. Reference tables

### 22.1 Materials

| Material | σ (10⁷ S/m) | δ (µm) at 10 / 24 / 47 / 76 GHz | Rq (µm) | Losses × copper | Practical note |
|---|---|---|---|---|---|
| Silver-plated copper (Ag ≥ 3 µm) | 6.10 | 0.63 / 0.42 / 0.30 / 0.23 | 0.3 | 1.0× | plating ≥ 3-5 δ; best for mm-wave RX |
| Silver-plated brass | 6.10 | 0.63 / 0.42 / 0.30 / 0.23 | 0.3 | 1.0× | brass machinability + silver losses |
| Copper C101 OFE (Weerg) | 5.85 | 0.65 / 0.42 / 0.30 / 0.24 | 2 | 1.0× | oxygen-free copper; ask for Ra ≤ 0.8 inside |
| Copper OFHC (Cu-ETP) | 5.80 | 0.65 / 0.43 / 0.30 / 0.24 | 0.4 | 1.0× | excellent conductor, oxidises: protect it |
| Copper C110 ETP (PCBWay) | 5.80 | 0.65 / 0.43 / 0.30 / 0.24 | 2 | 1.0× | electrolytic copper; ask for Ra ≤ 0.8 inside |
| Copper T2 (JLCCNC) | 5.70 | 0.65 / 0.43 / 0.31 / 0.24 | 2 | 1.0× | 99.9 % pure copper; ask for Ra ≤ 0.8 inside |
| 3D print + copper electroplating | 5.00 | 0.70 / 0.46 / 0.33 / 0.26 | 3 | 1.1× | print roughness dominates above 24 GHz |
| Gold-plated copper (Au flash on Ni) | 4.10 | 0.77 / 0.51 / 0.36 / 0.29 | 0.3 | 1.2× | avoid nickel underneath: it is magnetic and lossy |
| Pure aluminium 1050 | 3.50 | 0.84 / 0.55 / 0.39 / 0.31 | 0.6 | 1.3× | more conductive but soft |
| Aluminium 6082-T6 Anticorodal (Weerg) | 2.60 | 0.97 / 0.64 / 0.45 / 0.36 | 2 | 1.5× | corrosion resistant |
| Aluminium 6082/6061 T6 | 2.50 | 0.99 / 0.65 / 0.46 / 0.37 | 0.6 | 1.5× | light; anodise only outside |
| Aluminium 6061-T6 (JLCCNC, PCBWay) | 2.50 | 0.99 / 0.65 / 0.46 / 0.37 | 2 | 1.5× | the most common |
| Aluminium 2011 (Weerg) | 2.30 | 1.03 / 0.68 / 0.48 / 0.38 | 2 | 1.6× | for the lathe, excellent machinability |
| Aluminium 5052 (PCBWay) | 2.00 | 1.11 / 0.73 / 0.52 / 0.41 | 2 | 1.7× | corrosion resistant |
| Aluminium 7075-T6 Ergal (JLCCNC, PCBWay, Weerg) | 1.90 | 1.13 / 0.74 / 0.53 / 0.42 | 2 | 1.7× | very strong, conducts less than 6061 |
| Aluminium 2A12 / 2024 (PCBWay) | 1.74 | 1.18 / 0.78 / 0.56 / 0.44 | 2 | 1.8× | aerospace, poor conductor |
| Aluminium 5083 (Weerg) | 1.60 | 1.24 / 0.81 / 0.58 / 0.46 | 2 | 1.9× | marine grade, poor conductor |
| Brass H59 (JLCCNC) | 1.60 | 1.24 / 0.81 / 0.58 / 0.46 | 2 | 1.9× | machining brass |
| Brass H62 (JLCCNC) | 1.57 | 1.25 / 0.82 / 0.59 / 0.46 | 2 | 1.9× | brass |
| Brass CuZn39Pb3 | 1.50 | 1.28 / 0.84 / 0.60 / 0.47 | 0.4 | 2.0× | excellent on the lathe; losses ~2× copper |
| Brass C360 (PCBWay) | 1.50 | 1.28 / 0.84 / 0.60 / 0.47 | 2 | 2.0× | free-machining brass (like CuZn39Pb3) |
| Brass OT58 CuZn40Pb2 (Weerg) | 1.50 | 1.28 / 0.84 / 0.60 / 0.47 | 2 | 2.0× | free-machining brass |
| Bronze CuSn12 (Weerg) | 0.55 | 2.11 / 1.38 / 0.99 / 0.78 | 2 | 3.2× | high losses: not recommended for the inside |
| Stainless steel AISI 304 | 0.14 | 4.18 / 2.74 / 1.96 / 1.54 | 0.4 | 6.4× | structures only: high losses |
| Stainless steel 316L (JLCCNC, PCBWay, Weerg) | 0.13 | 4.29 / 2.81 / 2.01 / 1.58 | 2 | 6.6× | structures only: high losses |
| 3D print + copper paint | 0.10 | 4.94 / 3.25 / 2.32 / 1.83 | 5 | 7.6× | high losses, prototypes and low bands only |
| Titanium Ti-6Al-4V (PCBWay) | 0.06 | 6.49 / 4.26 / 3.05 / 2.40 | 2 | 10.0× | structures only: very high losses |

Above 76 GHz δ keeps falling with the square root of frequency: at 241 GHz it is about 0.13 µm for silver and 0.21 µm for aluminium 6082. The Simulation & S11 tab (§10.5) uses the conductivity, the roughness of the chosen finish and the plating thickness.

Materials carrying the name of a service (JLCCNC, PCBWay, Weerg) are those machined by these online CNC services; the roughness given (Rq ≈ 2 µm) is their standard finish (Ra 1.6–3.2 µm): asking for a polished inside (Ra ≤ 0.8 µm) lowers the losses. RF current flows in a layer a few δ thick: platings must be ≥ 3–5 δ, and a roughness comparable with δ increases the losses. mm-FeedLab turns the ohmic loss into added noise temperature (Laboratory).

### 22.2 General machining tolerance

| Band | Recommended | Notes |
|---|---|---|
| 24 GHz (and 10 GHz) | ±0.1 mm | inner diameters ≈ λ/100 |
| 47 GHz | ±0.05 mm | |
| 76 GHz | ±0.02 mm | |
| 122 / 134 GHz | ±0.01 mm | |
| 241 GHz | ±0.005 mm | λ = 1.24 mm, WR-4 or WR-3 guide on a UG-387 flange |

The thickness of the λ/4 plate has its own tighter tolerance (WR-42: ±0.087 mm); step depths above 200 GHz ±0.005 mm. The tolerance analysis (§9.6, and at 122/134/241 GHz §9.7) tells which dimensions need more accuracy.

### 22.3 Standard flanges (Flann; MIL-DTL-3922/67C)

| WR | Flange | Shape | Size (mm) | Hole positions (mm) | Hole Ø (published → mm-FeedLab) | Screw |
|---|---|---|---|---|---|---|
| WR-90 | UBR 100 | square | 41.40 | x ±15.49, y ±16.26 | 4.255 → 4.3 | M4 / 8-32 UNC |
| WR-75 | UBR 120 | square | 38.30 | x ±13.21, y ±14.25 | 4.085 → 4.1 | M3 / 6-32 UNC |
| WR-42 | UBR 220 (UG-595/U) | square | 22.41 | x ±8.13, y ±8.51 | 3.07 → 3.1 | M3 / 4-40 UNC |
| WR-28 | UG-599/U | square | 19.05 | x ±6.73, y ±6.35 | 2.98 → 3.0 | M2.5 / 4-40 UNC |
| WR-22, WR-19 | UG-383/U | round | Ø28.55 | PCD 23.81 (4 holes + 4 pins) | 3.05 → 3.1 | M2.5 / 4-40 UNC |
| WR-15 … WR-3 | UG-385/387/U (from WR-10: mod.) | round | Ø19.05 | PCD 14.29 (4 holes + 4 pins) | 3.05 → 3.1 | M2.5 / 4-40 UNC |

The millimetre-wave guides: **WR-12** 3.099 × 1.549 mm, **WR-10** 2.540 × 1.270, **WR-8** 2.032 × 1.016, **WR-6** 1.651 × 0.826, **WR-4** 1.092 × 0.546, **WR-3** 0.864 × 0.432 mm. Above 110 GHz the **IEEE 1785.2** standard defines a flange compatible with the UG-387 with inner precision dowels (Ø1.570 mm), which reduces the play between waveguide and plate (§9.7).

The default is the metric screw (first in the column) with square flanges and the UNC screw with round flanges; change it with **Screws** in 🔩 Assembly.

### 22.4 Screws, holes and heads

| Screw | Tap drill | Clearance (normal / medium) | Socket-head counterbore Ø × depth | Flat-head countersink Ø |
|---|---|---|---|---|
| M2 | 1.6 | 2.4 / 2.4 | 4.4 × 2.1 | 4.0 |
| M2.5 | 2.05 | 2.8 / 2.9 | 5.5 × 2.5 | 4.9 |
| M3 | 2.5 | 3.2 / 3.4 | 6.5 × 3.1 | 5.7 |
| M4 | 3.3 | 4.3 / 4.5 | 8.0 × 4.4 | 8.6 |
| 2-56 UNC | 1.78 | 2.6 | 4.2 × 2.3 | 4.6 |
| 4-40 UNC | 2.26 | 3.0 / 3.4 | 5.3 × 3.0 | 5.9 |
| 6-32 UNC | 2.70 | 3.7 / 3.9 | 6.1 × 3.7 | — |
| 8-32 UNC | 3.45 | 4.3 / 4.5 | 7.9 × 4.4 | 8.6 |

Socket heads ISO 4762 / ASME B18.3; flat heads ISO 7046 (90°) / UNC 82°. Blind threaded holes are drilled to an even number of millimetres; the thread reaches the end of the screw and stops 3 pitches (≥ 1 mm) before the bottom.

### 22.5 Smallest cutter and machining per band

| Band | Smallest cutter | Smallest corner radius | Depth tolerance |
|---|---|---|---|
| 24 GHz (and 10 GHz) | Ø1.0 mm | R0.50 mm | as the general tolerance |
| 47 GHz | Ø0.5 mm | R0.25 mm | as the general tolerance |
| 76 GHz | Ø0.5 mm | R0.25 mm | as the general tolerance |
| 122 / 134 GHz | Ø0.3 mm | R0.15 mm | ±0.01 mm |
| 241 GHz | Ø0.2 mm | R0.10 mm | ±0.005 mm |

A pocket or a step can be at most **4 times the cutter diameter** deep. The same rules apply to the stepped plate (§14.3), to the tools sheet and to the mill G-code (§17.6).


## 23. How far can you trust it: validation

A design program is only as good as its verification. The repository contains a **validation page**, `docs/VALIDATION.md` (linked from the README, Documentation section; it is not a tab of the app), that compares the **fast simulator** with **openEMS** using the same definition of efficiency:

- the **published feeds** at f/D 0.6 and 0.4, at 10.368 GHz (dimensions in λ, so valid for every band);
- the **f/D 0.4 projects** at 10.368 and 24.048 GHz on a 3 m dish;
- for each one: efficiency, gain, edge level and S11.

In short:

| Feed | Fast simulator compared with openEMS |
|---|---|
| Smooth-walled feeds (waveguide, cones, steps: W2IMU, Dual-Flare, Pickett-Potter, Skobelev…) | within about ±5 efficiency points (mean deviation +1.4) |
| VE4MA and Chaparral | underestimated by 13–14 points: openEMS is the reference |
| Axial Corrugated f/D 0.4 | not covered by the fast simulator |

The page also has a **Measurements** table to be filled with the results of amateurs (measured S11, −10 dB E/H width, η from Sun noise, who and when), from the file `docs/VALIDATION_MISURE.json`; it is rebuilt with `python tools/build_validation.py`. If you have measured a feed built with mm-FeedLab, send us the data with **🐞 Report a problem**: it will go into the table and the Credits.

## 24. Troubleshooting

### 24.1 Common problems

| Problem | What to do |
|---|---|
| "Windows protected your PC" | More info → Run anyway (§4.1) |
| The update window does not appear | press **🔄 Check for updates**: it shows the exact error |
| «Band change not allowed» | the band stays the project's: press **🧭 Start again from the Guided procedure** and choose band and feed again (§6.5) |
| At 241 GHz I cannot find my feed | for now at 241 GHz there are only W2IMU and Skobelev (§7.7) |
| W2IMU: «minimum aperture» with a yellow warning | the dish is too deep for the W2IMU: choose another feed (§10.5) |
| The plate optimised with the feed does not appear | run **Plate optimised with the feed** in 🖥️ Full-wave openEMS → ② New analysis and wait for the end of the series (§14.2) |
| A tab only shows "To start, select…" | choose band and material (sidebar), dish (Guided procedure), feed type (Feed design) |
| I changed a dimension but nothing happens | press **Apply changes** (Feed design) |
| The base is thicker than expected | the blind holes of the plate screws need depth: set the base thickness yourself, or use smaller screws or another scheme |
| The plate is larger than the flange | the plate screws need room (1 mm outside the counterbore): M2, flat heads, or set the size in Assembly → Advanced |
| "the screw heads touch the feed body" | lengthen the input waveguide or use the "screws from the waveguide side" scheme |
| VE4MA, Chaparral or Axial Corrugated show no S11 | the fast simulation is not available for these feeds: use openEMS (§10.4) |
| The project comparison does not appear | at least two projects are needed (the open project counts if its box is ticked) |
| The CST/HFSS/GRASP pattern cannot be read | check the export format (§18.5); GRASP needs polar cuts at φ = 0° and 90° |
| openEMS does not install or the bindings do not import | read the **Python version check** box in ① Installation: it says which Python is needed |
| An openEMS simulation shows "interrupted" | press **🔄 Refresh status**; if the log has really stopped, look at the log in ③ Simulations or at **🩺 Diagnostic info** |
| The results differ from my measurement | real dishes are 12–15 points lower; check focal length and feed position (phase centre at the focus); use **🧪 Measurements vs simulation** |

### 24.2 Reporting a problem

1. Press **🩺 Diagnostic info** and copy the text (or save it as `.txt`).
2. Press **🐞 Report a problem**: a GitHub issue opens with version, feed and band already filled in.
3. Paste the diagnostic text, describe what you did and, if you can, attach the project file (**📦 Project outputs → 💾 Project file**).

## 25. Glossary

Full explanation of the terms, with formulas and figures: §2.10.

| Term | Meaning |
|---|---|
| **f/D** | focal length / diameter; for offset dishes: the equivalent f/D seen by the feed |
| **Design f/D** | the f/D the feed is designed for, from the chosen illumination |
| **Edge taper** | level at the rim of the dish relative to the centre (dB) |
| **Spillover** | feed power that misses the dish: lost, and it picks up ground noise |
| **Illumination (taper) efficiency** | how uniformly the aperture is used |
| **Tsys** | system noise temperature: antenna + losses + preamplifier |
| **G/T** | gain over system temperature, the figure of merit for RX and EME |
| **Δ S/N** | change of the link signal-to-noise ratio compared with the starting design |
| **S11 / return loss** | mismatch at the feed input |
| **Phase centre** | the point the feed seems to radiate from: it goes at the focus |
| **Mode matching** | fast solver for circular-waveguide feeds made of steps and cones |
| **FDTD / openEMS** | free time-domain full-wave simulator; slower, but it sees the whole geometry |
| **Space mapping** | optimisation in which full-wave simulations correct the fast model |
| **Monte Carlo** | statistical analysis: many parts with random errors within the tolerance |
| **λ/4 plate** | quarter-wave matching section between circular and rectangular waveguide |
| **Plate optimised together with the feed** | plate sized with openEMS together with the feed, so that the total S11 (waveguide → plate → feed) is as low as possible |
| **Stepped transformer** | two or three rectangular windows in a row, each about λg/4 long: wider band and less critical dimensions |
| **UG-387 / IEEE 1785.2** | round flanges of the millimetre-wave guides; IEEE 1785.2 adds precision dowels above 110 GHz |
| **DXF / G-code** | 2D drawing for CAM / ISO program for the machine's numerical control |
| **Plating, Ra, Rq** | silver or gold layer on the inside; arithmetic and RMS roughness (Rq ≈ 1.25 Ra) |
| **Counterbore / countersink** | flat-bottomed seat for a cylindrical head / conical seat for a flat head |
| **6H, H7, m6** | ISO tolerance classes for internal threads, holes and pins |
| **Sun noise / Y** | ratio between the noise pointing at the Sun (or the ground) and the cold sky |

## 26. Step-by-step tutorial: 24 GHz W2IMU with a solid body down to the plate

In this chapter we build a complete project from start to finish, screen by screen: a **W2IMU dual-mode feed at 24.048 GHz** for the **240 cm Channel Master Type 243** offset dish, with the outside CNC-machined as a **solid body down to the plate** (Option 1), the **λ/4 plate screwed to the feed base with 4 M2 socket screws in counterbores**, the **full-wave check with openEMS at 100 cells/λ** and finally the **files for the CNC shop** (STEP, PDF and the package for a quote). All pictures are real captures of mm-FeedLab; the numbers you see are the ones you get by repeating the same steps. The tutorials at 122 GHz (§27) and 241 GHz (§28) show the new functions of the millimetre-wave bands.

### 26.1 Frequency: the band

In the sidebar open **Band** and choose **24.048 GHz (1.2 cm)**. Below it mm-FeedLab shows the band, 1.2 cm (λ = 12.466 mm): every dimension of the feed scales with λ.

![Sidebar: band 24.048 GHz, λ = 12.466 mm]({IMG}/tut_t01_band.jpg)

### 26.2 Feed material

Still in the sidebar choose **Feed material**. For a CNC-milled part **Aluminium 6082/6061 T6** is the most common and cheapest choice: under the menu mm-FeedLab shows the conductivity σ and the skin depth δ at this frequency, which go into the loss calculation. The input waveguide (**WR-42**) and the base shape (**Square**, like the flange) stay as proposed for the band.

![Material Aluminium 6082/6061 T6, WR-42 waveguide, square base]({IMG}/tut_t01b_material.jpg)

### 26.3 The dish

In the **🧭 Guided procedure** tab, under **Dish**, keep **Commercial catalogue (datasheets)**, choose **Manufacturer → Channel Master** and **Model → Channel Master Type 243 2.4 m**. The dish data appear on the right: offset, D 2400 mm, equivalent f/D seen by the feed **0.691**, subtended angle **79.6°**, gain at 60 % and Ruze loss for the surface accuracy. Polarisation **Linear**, goal **Maximum G/T (RX, EME, sun)**, means of construction **Lathe / CNC**.

![Guided procedure: Channel Master Type 243 2.4 m, equivalent f/D 0.691]({IMG}/tut_t02_dish.jpg)

### 26.4 Illumination

**Dish illumination → Automatic (recommended)**: mm-FeedLab picks the best edge taper for the G/T goal. For an exact taper choose *Edge taper chosen by me* and move the slider.

![Automatic dish illumination]({IMG}/tut_t03_illumination.jpg)

### 26.5 The feed: ranking and choice of the W2IMU

Press **🔎 Find the best feed**: mm-FeedLab designs and simulates every feed type for this dish and ranks them. In the ranking menu choose **W2IMU dual-mode** (even if it is not first: here we want this very feed) and press **➡️ Use this feed**.

![Feed ranking for the Channel Master 243 and choice of the W2IMU dual-mode]({IMG}/tut_t04_ranking.jpg)

The sidebar now sums up the chosen dish and feed.

![Sidebar with the D 2400 mm offset dish and the W2IMU dual-mode feed]({IMG}/tut_t05_sidebar.jpg)

### 26.6 Feed design

The **📐 Feed design** tab shows the computed dimensions (input waveguide diameter, aperture diameter, cone half-angle and length, phasing section), the axial section and the view from the mouth.

![Feed design of the W2IMU at 24.048 GHz]({IMG}/tut_t06_design.jpg)

### 26.7 CNC outside: solid body down to the plate (Option 1)

Open **🛠️ CNC machining of the outside**: the thumbnails show only the options that really give a different part. *Constant wall* (the tube follows the inside) is selected at first.

![Options for CNC machining of the outside]({IMG}/tut_t07_cnc.jpg)

Click the **Option 1: solid cylinder up to the end of the 1st cone** thumbnail (or its button): on the W2IMU, which has a single cone, the outside becomes a solid cylinder over the whole length, like a feed turned from solid bar. The inside does not change, so the electrical performance stays the same.

![Option 1 chosen: solid cylinder over the whole length]({IMG}/tut_t08_cnc_option1.jpg)

With the solid body all the way down **there is no separate base any more**: the *Feed base thickness* field is disabled and reads "no base: bottom of the solid cylinder". The plate screws will go into blind holes in the bottom of the cylinder. In the notes under the section mm-FeedLab confirms the total length (74.28 mm) and the outer diameter (Ø25.85 mm).

![Feed dimensions: base merged into the solid cylinder]({IMG}/tut_t09_base_merged.jpg)

### 26.8 Fast simulation, pattern and 3D model

The **📈 Simulation & S11** tab computes in a few seconds (mode matching) S11, radiation patterns, efficiency on the dish and phase centre.

![Fast simulation: S11 over the band]({IMG}/tut_t10_sim.jpg)

![Radiation patterns in the E and H planes]({IMG}/tut_t11_sim_pattern.jpg)

![Efficiency on the dish and phase centre]({IMG}/tut_t12_sim_eff.jpg)

**🌐 3D pattern** shows the feed pattern and the illuminated dish; **🧊 3D model** the real part, already with the solid body (drag to rotate, zoom with the buttons of the chart toolbar).

![3D pattern of the feed]({IMG}/tut_t13_lobe3d.jpg)

![3D model of the feed with the solid body]({IMG}/tut_t14_model3d.jpg)

### 26.9 Assembly: plate screwed on with M2 screws in counterbores

In the **🔩 Assembly** tab choose **Screws → Metric (M)** and the scheme **Plate screwed to the feed base with counterbored screws (waveguide screwed into the plate)**: the WR-42 waveguide screws into the plate (flange holes tapped M3 in the plate) and 4 socket screws, heads in the plate counterbores on the waveguide side, hold the plate to the feed. On the right, the section of the scheme with the part numbers.

![Assembly scheme: plate screwed to the feed base with counterbored screws]({IMG}/tut_t15_mount_scheme.jpg)

Open **⚙️ Advanced: holes, threads, counterbores, screws, plate**. The first tab, *Feed-base holes*, sums up the holes mm-FeedLab set by itself.

![Advanced: feed-base holes]({IMG}/tut_t16_mount_adv_holes.jpg)

In the **🔩 Waveguide → plate screws** tab the WR-42 flange screws (M3) stay, tapped in the plate.

![Waveguide screws tapped in the plate]({IMG}/tut_t17_mount_guide_screws.jpg)

In the **🟣 Plate → feed screws** tab keep *4 plate → feed screws (in the 4 free spots)* ticked, choose **M2** and the head **Socket head in a counterbore (ISO 4762)**. mm-FeedLab proposes the standard counterbore (Ø4.4 × 2.1 mm): 1.49 mm of plate is left under the head, more than the millimetre mm-FeedLab asks for at 24 GHz, so there is no warning.

![Plate → feed screws: M2 socket heads in counterbores]({IMG}/tut_t18_mount_m2.jpg)

The **⬛ Plate: size** tab shows the outer size of the plate, which with Option 1 is as wide as the cylinder (25.85 mm), and its λ/4 thickness (3.59 mm).

![Plate size]({IMG}/tut_t19_mount_plate_size.jpg)

Below, **Recommended screws** gives the screws to buy in commercial lengths: M3×8 socket screws for the waveguide (with a washer) and **4 × M2×10 ISO 4762** for the plate, with the length of thread working in the feed. The two 3D views show the plate and the drilled bottom of the feed.

![Recommended screws in commercial lengths]({IMG}/tut_t20_mount_screws.jpg)

![Plate and drilled feed in 3D]({IMG}/tut_t21_mount_3d.jpg)

The **🔍 3D detail of the plate – feed coupling** shows the screws in place, also from below, and the hole table.

![3D detail of the coupling]({IMG}/tut_t22_mount_detail.jpg)

![Detail from below: M2 heads in the counterbores]({IMG}/tut_t23_mount_detail_below.jpg)

![Hole table]({IMG}/tut_t24_mount_holes.jpg)

### 26.10 WR plate and drawing

The **🔲 WR plate** tab gives the dimensions of the λ/4 plate (WR-42 rectangular opening → round feed) and its files.

![λ/4 WR-42 plate]({IMG}/tut_t25_plate.jpg)

In **📄 Drawing & STEP** check material, title and general tolerance (±0.1 mm at 24 GHz) and press **📄 Create PDF**.

![Drawing & STEP of the feed]({IMG}/tut_t26_drawing.jpg)

### 26.11 Full-wave check with openEMS at 100 cells/λ

Open **🖥️ Full-wave openEMS**. In the **① openEMS installation** tab mm-FeedLab checks that openEMS is installed (the first time, follow the instructions in the same tab, see chapter 16).

![openEMS installed]({IMG}/tut_t27_openems_install.jpg)

In the **② New analysis** tab set: **Single simulation**, **band ±5 %** (move it from 10 to 5), 3 pattern frequencies, end of simulation −40 dB, **100 cells per λ** (the recommended value for this band), full sphere at f0, air around the feed 0.5 λ, 20 cells per λ in air, grading 1.4 and **Symmetry → half model (PEC wall x = 0)**: for a rotationally symmetric feed it gives the same result as the whole model with half the RAM and time.

![New openEMS analysis: 100 cells/λ, half model]({IMG}/tut_t28_openems_new.jpg)

Further down mm-FeedLab estimates cells, RAM and run time; press **▶️ Start in background**. The simulation runs while you keep using the app; for this feed it is about 27 million cells and, by mm-FeedLab's estimate, about 6 hours on a typical desktop PC.

![Resource estimate and start of the simulation]({IMG}/tut_t29_openems_new2.jpg)

### 26.12 openEMS results

When the simulation has finished the **③ Simulations** tab marks it as completed.

![openEMS simulation completed]({IMG}/tut_t32_openems_done.jpg)

In the **④ Results** tab choose the simulation: mm-FeedLab shows the full-wave S11, radiation patterns, efficiency on the dish and the comparison with the fast simulator. For this feed: **S11 −28.5 dB** at 24.048 GHz (below −20 dB over the whole simulated band, 22.85–25.25 GHz), **efficiency on the dish 70.9 %**, feed directivity 14.84 dBi, gain 54.14 dBi, G/T 33.31 dB/K, phase centre +0.95 mm. The full-wave S11 (solid line) follows the fast simulator (dashed): the design is confirmed before cutting metal. This simulation (25.2 million cells) took 56 minutes on a 4-core cloud server.

![openEMS results: full-wave S11]({IMG}/tut_t33_openems_results.jpg)

![openEMS results: radiation patterns]({IMG}/tut_t34_openems_results2.jpg)

![openEMS results: efficiency and comparison]({IMG}/tut_t35_openems_results3.jpg)

### 26.13 The files for the CNC

In the **📦 Project outputs** tab there are three steps, in this order. First: **🛠️ Check mechanical feasibility**, which checks thicknesses, holes, counterbores, threads and screws of feed and plate: here all green, ready for production (the washer under the M3 waveguide screws is listed among the checks).

![Mechanical feasibility: ready for production?]({IMG}/tut_t36_feasibility.jpg)

![Mechanical feasibility, detail]({IMG}/tut_t37_feasibility2.jpg)

Second: tick **✅ Select all (complete package)** and press **⚙️ Generate**: mm-FeedLab prepares PDF drawings, STEP, STL, report and project files, to download one by one or all together in a ZIP.

![Choice of the files to generate]({IMG}/tut_t38_outputs_select.jpg)

![Generated files ready to download]({IMG}/tut_t39_outputs_files.jpg)

Third: **💶 What does it cost to make?** gives a price ESTIMATE for feed and plate (1 piece and 10 pieces, Asia, Europe, USA); **📦 Prepare the package (STEP + PDF)** makes the ZIP with the two STEP files and the two PDFs to upload to an online CNC service for a real quote.

![Price estimate]({IMG}/tut_t40_cost.jpg)

![STEP + PDF package for the quote]({IMG}/tut_t41_package.jpg)

The feed is designed, checked full-wave and ready for the shop. Chapter 29 shows how to order it from JLCCNC, together with the plate, with an economical order. Once the part is built, load the measured S11 and the Sun noise in the **🧪 Measurements vs simulation** tab (chapter 18).


## 27. Tutorial: Pickett-Potter at 122 GHz for a 65 cm offset

A **Pickett-Potter feed at 122.25 GHz** for the **Fuba DAA 650** offset, in **copper**, with **WR-8** waveguide, a **2-step plate in one piece**, a tolerance check in micrometres and files for the CNC. The images are real screenshots of mm-FeedLab.

### 27.1 Band, material and waveguide

In the sidebar choose **Band → 122.25 GHz (2.5 mm)**, **Feed material → Copper OFHC (Cu-ETP)** and **Waveguide, round flange → WR-8** (UG-387/U mod. flange, circular feed base). Below the material mm-FeedLab shows the skin depth: 0.19 µm at this frequency.

![Sidebar: 122.25 GHz, copper, WR-8]({IMG}/t122_01_sidebar.jpg)

### 27.2 The dish and the feed

In **🧭 Guided procedure** choose **Catalogue → Fuba → DAA 650**: 600 × 650 mm offset, equivalent f/D 0.70, opening angle 78.4°. Goal **Maximum G/T**, illumination **Automatic**. Press **🔎 Find the best feed**: first in the ranking is the **Pickett-Potter** (estimated η 78.9 %). Choose it and press **➡️ Use this feed**.

![Ranking of the feeds for the DAA 650 at 122 GHz]({IMG}/t122_03_ranking.jpg)

### 27.3 The band is now fixed

From now on the band cannot be changed: if you choose another band, mm-FeedLab refuses it with the yellow warning and offers **🧭 Start again from the Guided procedure** (§6.5). Leave 122.25 GHz.

![Band change refused]({IMG}/t122_04_band_locked.jpg)

### 27.4 Simulation and dish + feed system

In **📈 Simulation & S11** look at S11 and patterns. In the **🛰️ Dish + feed system** box choose **Inner finish → Fine turned (Ra 0.4 µm)** and **Guide length → 30 mm** of WR-8 to the preamplifier. With 30° elevation and 1.6 dB zenith attenuation: **system η 62.7 %**, **gain 55.7 dBi**, **G/T 32.0 dB/K**. The line below says that roughness almost doubles the losses (×1.94) and that the 30 mm of WR-8 lose 0.21 dB: shortening the guide matters more than the finish.

![Dish + feed system at 122 GHz]({IMG}/t122_07_system.jpg)

### 27.5 Assembly and 2-step plate

In **🔩 Assembly** keep the **— recommended** scheme for the round flange. In **🔲 WR plate** choose **Number of steps → 2** and **Machining → one piece milled from both sides**: step 1 is milled from the WR side, step 2 from the feed side, depths 0.632 and 0.624 mm ± 0.015, cutter Ø0.3 mm (R0.15 in the corners).

![2-step plate in one piece]({IMG}/t122_10_plate.jpg)

Below, the enlarged windows and the **steps in 3D**, cut open by a quarter.

![Steps in 3D]({IMG}/t122_12_plate_3d.jpg)

### 27.6 openEMS: plate optimised together with the feed

In **🖥️ Full-wave openEMS → ② New analysis** choose **Analysis type → Plate optimised with the feed**, keep **100 cells/λ** and start it. mm-FeedLab simulates WR-8 waveguide + plate + feed several times and corrects the two steps until the total S11 falls below −40 dB. At the end the 🔲 WR plate tab uses the plate found by itself (§14.2).

![Plate optimised with the feed: settings and estimate]({IMG}/t122_13_openems_joint.jpg)

### 27.7 Tolerances in micrometres

In **🎛️ Laboratory → 📏 Millimetre-wave tolerances** keep **±10 µm** and **UG-387 with standard pins (71 µm)**, then **🎲 Analyse feed + plate + flange**. Yield 100 %, typical S11 −29.6 dB, worst −25.9 dB. **What weighs most on the S11**: the WR-8 flange offset (−31.9 dB), then the plate (−36.7 dB), much less the feed (−54.8 dB).

![Feed + plate + flange Monte Carlo at 122 GHz]({IMG}/t122_16_mmtol_result.jpg)

### 27.8 The files for the CNC

In **📦 Project outputs** tick the five **CNC machining** boxes (DXF and G-code for lathe and mill, tools sheet) together with the drawings and the STEP files, and press **⚙️ Generate**. In the output folder you find `…_lathe.dxf`, `…_lathe.nc`, `…_plate_mill.dxf`, `…_plate_mill.nc` and `…_cnc_advice.txt`. Simulate the G-code on your machine before cutting (§17.6).

![Files for the CNC generated]({IMG}/t122_20_outputs_files.jpg)

## 28. Tutorial: W2IMU at 241 GHz with a 3-step plate

A **W2IMU dual-mode feed at 241.92 GHz** for the **SHF Microwave 300 mm, f/D 0.6** prime-focus dish, in **silver-plated copper**, with **WR-4** waveguide, a **3-step** plate of stacked plates, an **IEEE 1785.2** flange and files for the CNC.

### 28.1 Band, material and waveguide

Choose **Band → 241.92 GHz (1.2 mm)**, **Material → Copper silver-plated (Ag ≥ 3 µm)** (δ = 0.13 µm) and **Waveguide → WR-4** (1.092 × 0.546 mm, UG-387/U mod. flange).

![Sidebar: 241.92 GHz, silver-plated copper, WR-4]({IMG}/t241_01_sidebar.jpg)

### 28.2 The dish and the feed

In **🧭 Guided procedure** choose **Catalogue → SHF Microwave → 300 mm f/D 0.6** (opening angle 90.5°). At 241 GHz the ranking contains only **Skobelev** and the **W2IMU** family (§7.7). Choose **W2IMU dual-mode** and press **➡️ Use this feed**. From here the band stays fixed.

![Ranking at 241 GHz: only Skobelev and W2IMU]({IMG}/t241_03_ranking.jpg)

### 28.3 Dish + feed system

In **📈 Simulation & S11 → 🛰️ Dish + feed system** the setup is **Prime focus** (feed blockage 8.9 mm). Choose **Inner finish → Polished (Ra 0.2 µm)**, keep **3 µm** of silver and enter **20 mm** of WR-4 to the preamplifier. Result: **η 58.9 %**, **gain 55.3 dBi**, **G/T 31.1 dB/K**. The 20 mm of WR-4 lose 0.32 dB, more than the feed (0.05 dB): at 241 GHz the preamplifier belongs right on the flange.

![Dish + feed system at 241 GHz]({IMG}/t241_07_system.jpg)

### 28.4 Assembly

In **🔩 Assembly** the recommended scheme for the round flange is **Waveguide screws threaded into the base + pins**: the waveguide screws (4-40 UNC, M2.5 with metric screws) go through flange and plate and screw into the base; the flange pins align everything.

![Assembly at 241 GHz]({IMG}/t241_09_mount.jpg)

### 28.5 3-step plate

In **🔲 WR plate** choose **Number of steps → 3**: three stacked plates, centred on the pins. The table gives for each step a, b, R = 0.10 mm (cutter Ø0.2 mm) and the depth with **±0.005 mm**.

![3-step plate at 241 GHz]({IMG}/t241_10_plate.jpg)

![Steps in 3D, stacked plates]({IMG}/t241_12_plate_3d.jpg)

Then, as at 122 GHz (§27.6), run **Plate optimised with the feed** in openEMS at 100 cells/λ: with 3 steps it looks for a null S11 at three frequencies over f0 ± 2 %.

### 28.6 Tolerances and IEEE 1785.2 flange

In **🎛️ Laboratory → 📏 Millimetre-wave tolerances** enter **±5 µm** and **IEEE 1785.2 with precision dowels**, then **🎲 Analyse feed + plate + flange**. Yield 100 %, typical S11 −29.7 dB, worst −26.5 dB. With precision dowels the flange weighs little (−44.7 dB): now the plate (−35.6 dB) and the feed (−39.4 dB) count. Also try **UG-387 with standard pins** to see how much it changes.

![Monte Carlo at 241 GHz with IEEE 1785.2 flange]({IMG}/t241_16_mmtol_result.jpg)

### 28.7 Feasibility and files for the CNC

In **📦 Project outputs** press **🛠️ Check mechanical feasibility**: all green, ready for production.

![Mechanical feasibility at 241 GHz]({IMG}/t241_18_feasibility.jpg)

Tick the **CNC machining** files and press **⚙️ Generate**. With 3 steps the mill G-code and DXF have one program and one view per stacked plate. Below Ø1.5 mm the tools sheet suggests a Swiss-type lathe or electroforming for the feed.

![Files for the CNC at 241 GHz]({IMG}/t241_20_outputs_files.jpg)

The feed is ready for the workshop. Once it is built, compare the measurements in **🧪 Measurements vs simulation** (chapter 18).


## 29. Tutorial: ordering the 24 GHz feed and its plate from JLCCNC

This tutorial continues the one in chapter 26: the **24.048 GHz W2IMU** with a solid body and the **λ/4 plate** fixed with 4 M2 screws. Now we have them made by **JLCCNC** (Shenzhen, China), one of the services listed under **🌍 Online CNC workshops**, with an **economical** order: ordinary aluminium (**6061**), **standard tolerances**, **threads yes**, no expensive options and only a **smooth as-machined** finish, with no treatment. mm-FeedLab has no business agreement with JLCCNC and sends no file: you place the order yourself on the website. The website options are those of December 2026 and may be renamed; their meaning stays the same.

### 29.1 Are standard tolerances enough?

By default JLCCNC works to the general tolerance **ISO 2768-m** (medium class): ±0.1 mm up to 6 mm, **±0.2 mm from 6 to 30 mm**, ±0.3 mm from 30 to 120 mm. At 24 GHz the mm-FeedLab drawing asks for ±0.1 mm: a workshop reads that as a tighter request, which can raise the price. Before ordering, check that the standard class is enough for the feed: in **🎛️ Laboratory → 🎯 Fabrication tolerances and yield** set **Machining tolerance ± 0.200 mm** and press **🎲 Analyse tolerances**.

![Monte Carlo with ±0.2 mm: 100 % yield]({IMG}/tut_j01_tolerance.jpg)

With ±0.2 mm on every dimension the **yield is 100 %**: the mean G/T loss is **−0.008 dB**, the efficiency stays between 70.8 and 71.7 % and the worst S11 (95 % of the parts) is **−26.0 dB**. The table of critical dimensions shows that the aperture diameter B matters most, but ±0.2 mm is fine for it; the input A and the phasing length C would even accept ±0.5 mm. At 24 GHz the economical order costs nothing in performance.

![Critical dimensions and recommended tolerance with ±0.2 mm]({IMG}/tut_j02_tolerance2.jpg)

The smooth as-machined finish is enough too: with the inside at Ra 3.2 µm instead of polished to Ra 0.2 µm, the feed losses go from 0.016 to 0.028 dB, less than 1 K of extra noise. So there is no need to ask for internal polishing, which is charged separately.

### 29.2 The drawing with the standard tolerance

In **📄 Drawing & STEP** set the **General machining tolerance** to **0.200** and write the material **in English**, because a Chinese workshop reads the drawing: for example `Aluminium 6061-T6, as machined, smooth, deburred, no anodizing`. Then press **📄 Create PDF**. The hole tolerances do not change: threads ISO 6H, through holes +0.1/0, counterbores +0.2/0.

![Drawing & STEP: ±0.2 mm tolerance and material in English]({IMG}/tut_j03_drawing_tol.jpg)

The only dimension that stays tighter is the **λ/4 thickness of the plate** (±0.087 mm, marked "critical"): it is the one that does the matching, so leave it as it is. It is only slightly below the ±0.1 mm of class m for that thickness.

### 29.3 The package for the order

In **📦 Project outputs**, under **💶 What does it cost to make?**, press **📦 Prepare the package (STEP + PDF)** and then **⬇️ Download the package (ZIP)**. The mm-FeedLab estimate for Asia is about 50 € for one feed + plate; JLCCNC gives the real price.

![Price estimate and package for the quote]({IMG}/tut_j04_package.jpg)

The ZIP holds four files, two for each part, with **the same name** for the STEP and the PDF of the same part, as JLCCNC asks:

| File | What it holds |
|---|---|
| `w2imu_24p048GHz.stp` | the feed in 3D: all the machining |
| `w2imu_24p048GHz.pdf` | feed drawing; sheet 2 gives the 4 M2 tapped holes (tap drill Ø1.6 depth 10, thread depth 8.8) |
| `plate_WR-42_24p048GHz_V.stp` | the plate in 3D |
| `plate_WR-42_24p048GHz_V.pdf` | plate drawing: 4 M3 tapped through holes (tap drill Ø2.5) for the WR-42 flange and 4 Ø2.4 holes with Ø4.4 counterbores for the M2 screws |

In the STEP files the tapped holes are modelled at the **tap drill diameter**: that is exactly what JLCCNC wants, and it cuts the thread from the PDF.

![Sheet of the feed's tapped holes: 4 × M2]({IMG}/tut_j06_drawing_feed.jpg)

![Plate drawing: tapped M3 holes and counterbores for the M2 screws]({IMG}/tut_j07_drawing_plate.jpg)

### 29.4 The JLCCNC order, step by step

**1.** Open **jlccnc.com** (from the link in **🌍 Online CNC workshops**) and create an account: you need it to find your files again and to follow the order.

**2.** Press **Get Instant Quote** and upload the four files (or the ZIP). JLCCNC pairs the STEP and the PDF with the same name and makes **one line per part**: the feed and the plate are ordered separately, never as an assembly.

**3.** For **each part** choose the economical options:

| Option on the website | Choose | Why |
|---|---|---|
| Material | **Aluminum 6061** | ordinary aluminium, the cheapest; 7075 costs more and conducts less |
| Surface finish | **As machined** | the cheapest finish: the part comes off the machine smooth and is deburred; no anodizing (it insulates the surfaces), no bead blasting |
| Threads | **Yes** | the M2 holes of the feed and the M3 holes of the plate must be tapped; the sizes are in the PDF |
| Tolerance | **standard** (ISO 2768-m) | do not ask for tighter tolerances: at 24 GHz they are enough (§29.1) |
| Roughness / appearance | **standard** (Ra 3.2 µm) | Ra 1.6 or 0.8 cost more and are not needed here |
| Quantity | **1** (or as many as you want, up to 20) | above 20 parts the price is not automatic |

Add nothing else: no **Mirror polishing**, no coloured anodizing, no laser marking, no inspection report, no express shipping unless you need it. Each of these raises the price.

**4.** In the **order remarks** write:

`General tolerance ISO 2768-m on all dimensions. Threads per PDF: M2 (feed) and M3 (plate), ISO 6H. As machined, deburred, smooth. No anodizing, no bead blasting.`

This way the workshop does not read the "accuracy λ/100" in the title block as a special tolerance.

**5.** Accept the terms and submit with **Review Before Payment**: an engineer checks the files within 2–4 working hours (Mon–Sat, China time) and sends you the final quote. You pay only afterwards, by PayPal or card.

**6.** Check in the quote that material, threads and finish are the ones you chose, then pay. You can follow the order on the website.

### 29.5 When the parts arrive

- Check with a caliper the diameters A (Ø9.47 mm) and B (Ø21.85 mm) and the plate thickness (3.59 mm).
- Try the screws: 4 × **M2×10 ISO 4762** for the plate and the **M3** screws of the WR-42 flange (§26.9).
- Mount the feed and measure the S11 or the sun noise; compare the measurements in **🧪 Measurements vs simulation** (chapter 18).


*mm-FeedLab is free software (GNU GPL v3.0 or later), © 2026 Ivan De Cesaris, IZ0JNY, with no warranty of any kind: the results are design estimates to be verified with full-wave simulation and measurements. Sources: W1GHZ Online Microwave Antenna Book, OE2IGL design guide, Balanis, Kildal and the works listed in the Credits tab.*
