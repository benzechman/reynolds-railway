<picture><source media="(prefers-color-scheme: dark)" srcset="assets/01_intro_dark.svg"><img alt="Reynolds Railway: Winston-Salem Streetcar Study. Senior capstone, team of four, Fall 2026. For my senior capstone, my team of four is studying the feasibility of a five-station electric streetcar network linking Wake Forest's campuses, the Innovation Quarter, and healthcare hubs, with the City of Winston-Salem's Department of Transportation as our primary stakeholder. The project answers a transit system that only 1.3% of residents currently use." src="assets/01_intro_light.svg" width="100%"></picture>

<a href="https://claude.ai/artifact/L5r66M8fBkwAvu2PuxXq3G"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/02_corridors_dark.svg"><img alt="The corridors, drawn from the route geometry in this repository. Corridor A: University Pkwy, Wake Forest Reynolda Campus to the R-Line wye, 3.71 mi as drawn on the corridor map. Corridor B: Reynolds Blvd, Indiana Ave and the NCDOT R-Line, to the A + B wye, 4.22 mi as drawn on the corridor map. Station hubs: Wake Forest Reynolda Campus; The Grounds; Innovation Quarter; Union Station at Winston-Salem State University; Atrium Health Wake Forest Baptist Medical Center. Live corridor map: claude.ai/artifact/L5r66M8fBkwAvu2PuxXq3G" src="assets/02_corridors_light.svg" width="100%"></picture></a>

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/03_my_part_dark.svg"><img alt="My part. Built the traffic workbook and analyzed six University Parkway segments (4,212 m) with NCDOT counts. Found the busiest block at V/C 0.69 today, 1.38 with a lane removed, and 0.71 with the 2045 streetcar, so it can share the road. Proposed a five-way intersection redesign; led outreach and the schedule. Chart: volume to capacity on the busiest block, 0.69 today, 1.38 with a lane removed, 0.71 with the 2045 streetcar, against a line at 1.00." src="assets/03_my_part_light.svg" width="100%"></picture>

<p align="center">
  <a href="https://claude.ai/artifact/L5r66M8fBkwAvu2PuxXq3G">Live corridor map</a> |
  <a href="#deliverables">Deliverables</a> |
  <a href="reports/">Reports</a> |
  <a href="slides/">Slides</a> |
  <a href="geo/">Route geometry</a> |
  <a href="analysis/route-solver/">Route solver</a>
</p>

## What the project is

For my senior capstone, my team of four is studying the feasibility of a five-station electric streetcar network linking Wake Forest's campuses, the Innovation Quarter, and healthcare hubs, with the City of Winston-Salem's Department of Transportation as our primary stakeholder. The project answers a transit system that only 1.3% of residents currently use.

What the team's own decks say about the study:

- **The task** (Design Review 1, slide 4): connect Wake Forest Reynolda Campus, The Grounds, and Wake Downtown; reduce city-wide emissions; account for daily and peak ridership capacity; modernize public transportation.
- **The gap** (Design Review 1, slide 3): "1.3% of Winston-Salem residents currently use the bus system." Wait times improved from 60 to 30 minutes, but that required closing select routes.
- **The mode** (Design Review 1, slide 7): light rail is built for regional commuting on lines of about 15 to 20 mi with mostly dedicated track; a streetcar is built for local circulation in the city core on about 2 to 5 mi in mixed traffic or transit-only lanes. The proposal on slide 8 reads "5 Stations · Campus-to-Downtown Corridor · CAF Urbos 3 Streetcar".
- **The design limits** (Design Review 1, slide 9): at least 14 ft of vertical clearance, at most 6% sustained grade, at least a 66 ft turning radius, fully electric through an overhead contact system.
- **The five station hubs** (Design Review 1, slide 8, and the station list in the corridor map): Wake Forest Reynolda Campus, The Grounds, Innovation Quarter, Winston-Salem State University, Atrium Health.

This is student coursework for a feasibility study (EGR 314, Fall 2026; the capstone continues in EGR 315 in Spring 2027). The traffic results are planning-level, the costs in the decks are order of magnitude, and nothing here is a City of Winston-Salem document or has been reviewed by the City.

## Route options

Four route concepts link Reynolda Campus and Wake Downtown, each built on a corridor that already exists. The lengths, the pass and fail marks and the ranks below are read from Figures 1 and 2 of the [conceptual design document](reports/conceptual-design-individual.pdf) (November 22, 2026).

| Concept | Route | Length | Reaches all three required hubs | Rank total (lower is better) |
|---|---|---|---|---|
| **A** | University Parkway past The Grounds, then Marshall St and 4th St into downtown | 3.5 mi | Pass, 3 of 3 | 8, carried forward |
| **B** | Reynolds Boulevard, then the inactive NCDOT rail line beside US 52 | 4.3 mi, 2.0 mi of it on the old rail bed | Fail, 2 of 3 (misses The Grounds as drawn) | 6, out at step 1 |
| **C** | The loop, A and B joined | 7.9 mi | Pass, 3 of 3 | 12 |
| **D** | Reynolda Road past Hanes Park | not measured | Fail, 2 of 3 (misses The Grounds as drawn) | 13, out at step 1 |

<p align="center">
  <img src="media/route-options/option-a-university-parkway.jpg" width="24%" alt="Option A: University Parkway">
  <img src="media/route-options/option-b-reynolds-blvd-rail-corridor.jpg" width="24%" alt="Option B: Reynolds Blvd and the rail corridor">
  <img src="media/route-options/option-c-the-loop.jpg" width="24%" alt="Option C: the loop">
  <img src="media/route-options/option-d-reynolda-road.jpg" width="24%" alt="Option D: Reynolda Road">
</p>
<p align="center"><sub>Options A, B, C and D, left to right. Basemap credit: see <a href="media/README.md">media/README.md</a>.</sub></p>

The screen runs in two steps. The requirement to reach Reynolda Campus, The Grounds and Wake Downtown (SR-01) is a gate, and only the concepts that pass it are ranked on traffic capacity kept, travel time, grade and geometry, and community and historic impact.

<p align="center">
  <img src="media/figures/route-concepts-a-to-d.png" width="80%" alt="Four possible streetcar routes, Reynolda Campus to downtown Winston-Salem, with lengths and the required stops each one reaches">
</p>
<p align="center">
  <img src="media/figures/two-step-route-screen.png" width="80%" alt="Two-step screen: a must-have check on reaching all three stops, then a rank on four requirements. A totals 8 and is carried forward, C totals 12, B and D are out at step 1">
</p>

The document's own conclusion, quoted: "A is the concept I carry forward, with one open flag. A terrain check with USGS 3DEP elevation data read 7.5% and 8.0% over the steepest 200 m of the two descent blocks toward downtown, above the 6% SR-08 limit." It adds that "A needs survey grades before it is final, and a short spur that brings B to The Grounds is worth testing as a rival."

The team's [Design Review 2](slides/design-review-2.pdf) (slide 4) maps Corridor A and Corridor B together as the "proposed station hubs and initial selected corridors". Those two lines are the ones in [`geo/`](geo/) and in the header of this page.

### Downtown: which cross street

Corridor A has to cross downtown from Marshall St to Patterson Ave. Each block was graded 1 to 3 on six checks (V/C, V/C with the streetcar, lane width, signals, parking, rail crossings) and the block scores were averaged by length.

| Street | Score, out of 3 | Note on the slide |
|---|---|---|
| Cherry | 2.67 | North-south link only, does not cross downtown |
| 8th / MLK | 2.51 | 15,500 cars/day, ends 0.44 mi from the rail |
| 5th | 2.46 | 2-block jog down Patterson, 45 spaces lost |
| 7th | 2.46 | Rail crossing, 0.32 mi jog, 4 more signals |
| **4th** | 2.43 | **Chosen.** Lands at N Patterson, by the R-Line |

Source: Design Review 2, slide 8. The [route solver](analysis/route-solver/) then treats the same crossing as a shortest-path problem. It disagrees with the choice on traffic grounds alone, and the conceptual design document says so: "MLK/8th St came out lowest (Z = 0.226), and 4th St, the street we chose, came fourth (0.255). In 10,000 runs with random weights on the six checks, 4th St never won. Ultimately, traffic alone does not justify 4th St. We chose it for the destinations along it and its short run on Patterson Ave to the rail connector".

<p align="center">
  <img src="media/figures/tc3-downtown-why-4th-street.png" width="53%" alt="Slide: Downtown, why 4th Street. Cross-town street scores out of 3">
  <img src="media/map/map-downtown-candidate-streets-3d.jpg" width="43.5%" alt="Corridor map, 3D view of downtown: the chosen route in blue and the other candidate streets in red">
</p>
<p align="center"><sub>Right: downtown candidate streets from the corridor map, 3D view. Chosen route in blue, other candidates in red, the active K-Line dashed.</sub></p>
<p align="center">
  <img src="media/figures/downtown-solver-result.png" width="80%" alt="Downtown solve: cost of each cross street at equal weights, and share of 10,000 random-weight runs won">
</p>

## Traffic analysis: headline results

- Built the traffic workbook and analyzed six University Parkway segments (4,212 m) with NCDOT counts.
- Found the busiest block at V/C 0.69 today, 1.38 with a lane removed, and 0.71 with the 2045 streetcar, so it can share the road.

The numbers behind those two lines, for University Pkwy past The Grounds:

| Case | V/C | Control delay | Level of service | Source |
|---|---|---|---|---|
| Today, mixed traffic | 0.69 | 21.2 s/veh | C | Technical Check-In 2 |
| 2045, mixed traffic, 1.5% annual growth | 0.95 | 35.5 s/veh | D | Technical Check-In 2 |
| Today, one of the two lanes given to the streetcar | 1.38 | about 202 s/veh | F | Technical Check-In 2 |
| 2045 with the streetcar sharing the road | 0.71 | | C | Design Review 2, slide 7 |
| 2045 with the streetcar in its own lane | 0.91 | | D | Design Review 2, slide 7 |

How the workbook gets there ([Technical Check-In 2](reports/technical-check-in-2-traffic-workbook.pdf)):

- Pathway A1 is broken into six segments between signalized intersections, 284 m to 1,060 m each, 4,212 m (2.62 mi) in total, with each segment's 2025 AADT, K-factor and D-factor taken from NCDOT's AADT database.
- The busiest stretch carries 23,500 vehicles per day. 23,500 × 0.100 (K) × 0.513 (D) ÷ 0.92 (PHF) gives a peak flow of 1,311 veh/h, against a capacity of 2 lanes × 1,900 × 0.50 (g/C) = 1,900 veh/h.
- Delay is the HCM control-delay equation on a 100 s cycle. LOS D or better counts as acceptable.
- The 2045 streetcar case counts people, not cars ([Technical Check-In 3 slides](slides/technical-check-in-3-traffic-slides.pdf)): one Urbos 3 carries 150 riders, cars removed = riders ÷ 2, so a streetcar every 10 minutes removes 450 cars/h. The slide labels this the best case: full trains, every rider a former driver.

<p align="center">
  <img src="media/figures/tc3-traffic-at-the-grounds.png" width="49%" alt="Slide: Traffic at the Intersections. Peak-direction V/C at The Grounds: 0.69 today, 0.95 in 2045, 0.71 with the streetcar, 1.38 with a lane removed, 0.91 in 2045 with its own lane">
  <img src="media/figures/vc-and-grade-by-block.png" width="49%" alt="Chart: Route A on University Parkway, V/C per block today and in the design year, in mixed traffic and with one lane given to the streetcar, and the grade of each block against the 6% limit">
</p>
<p align="center">
  <img src="media/map/map-the-grounds-3d.png" width="46.5%" alt="Corridor map, 3D view of University Pkwy at The Grounds with level of service markers at the signals">
  <img src="media/map/map-delay-beam-university-pkwy.png" width="51.5%" alt="Corridor map, close view of a delay marker reading LOS D, 38 s">
</p>
<p align="center"><sub>Bottom row: the same results on the corridor map. The map marks them PRELIMINARY and "sample LOS, not Synchro output".</sub></p>

Limits the documents state themselves:

- The City had not yet provided turning-movement counts, so turning volumes are estimated from each leg's AADT with the Furness method (NCHRP Report 765). Synchro had not been run.
- Two grades are flagged against the 6% limit in Technical Check-In 2 (a 4.5% median grade on A-02 and about 5.8% at the end of A-06), and the later terrain check read 7.5% and 8.0% over the steepest 200 m of two blocks.
- The conceptual design document, written a month later, uses 23,000 vehicles per day at block A-03 and gets 0.68 in mixed traffic and 1.35 with a lane given up, where Technical Check-In 2 uses 23,500 and gets 0.69 and 1.38.

## The five-way intersection

- Proposed a five-way intersection redesign; led outreach and the schedule.

The intersection is where Indiana Ave, N Patterson Ave and Inverness St NE meet on Corridor B. From [Technical Check-In 4](reports/technical-check-in-4-indiana-ave-five-way.pdf):

| | Today or no change | Recommended design |
|---|---|---|
| Layout | Five legs, a free-flow slip lane, a 39° skew that stretches the 60 ft crossing to 95 ft, and an active freight crossing within 240 ft of the signal | Inverness and the slip lane closed, four legs |
| Signal | Three phases on a 100 s cycle | Two phases on a 70 s cycle |
| Car delay | 24.6 s/veh today (LOS C), 26.4 s in 2045 | 16.3 s/veh (LOS B) |
| Streetcar wait per pass | 27.1 s | about 2.3 s, with a queue-jump lane and transit signal priority |
| Screening score, out of 5 | 2.40 | 4.30 |

Six options were screened in a weighted matrix (streetcar delay 25%, car delay 20%, conflict points 20%, cost 15%, freight line 10%, land 10%): simplify and square 4.30, realign to 90° 3.80, roundabout 3.70, dedicated lane 3.00, signal priority only 2.90, no change 2.40. The roundabout had the lowest car delay (12.3 s) but fails at the railroad, because the 240 ft between the node and the gate stores 19 cars. The document's stated limits: planning-level results, an estimated volume on Patterson north, order of magnitude costs, Synchro not run yet.

<p align="center">
  <img src="media/figures/five-way-existing-problems.png" width="49%" alt="Slide: Existing, five problems at one signal: 39 degree skew, Inverness St, slip lane, rail gate, driveway">
  <img src="media/figures/five-way-screening-matrix.png" width="49%" alt="Slide: Screening matrix of six options, simplify and square chosen at 4.30 out of 5">
</p>
<p align="center">
  <img src="media/figures/five-way-recommendation.png" width="70%" alt="Slide: Recommendation, simplify and square: plaza, streetcar first, short crossings, rail tie-in">
</p>
<p align="center"><sub>From the <a href="slides/technical-check-in-4-indiana-ave-five-way-slides.pdf">Technical Check-In 4 slides</a>. The slide's own note: Bing Maps aerial with design overlay, AI renders show the idea, not the exact site.</sub></p>

## The corridor map

**[Open the live Reynolds Railway Corridor Explorer](https://claude.ai/artifact/L5r66M8fBkwAvu2PuxXq3G)**: both corridors in 2D and 3D, the station hubs, the traffic results by segment and intersection, and a ride along each corridor. A saved copy of the page's HTML is in [`map/`](map/), with notes on what the copy does and does not include.

<p align="center">
  <img src="media/map/map-reynolda-campus-station.png" width="62%" alt="Corridor map, 3D view near the Wake Forest Reynolda Campus station at the start of Corridor A">
  <img src="media/map/map-ride-view-phone.png" width="23%" alt="Corridor map on a phone: ride view along Corridor A">
</p>

Each corridor also has a ride-through rendered in Google Earth Studio. The previews below are seven seconds of each.

<p align="center">
  <img src="media/rides/corridor-a-ride-preview.webp" width="49%" alt="Ride along Corridor A, Google Earth Studio render">
  <img src="media/rides/corridor-b-ride-preview.webp" width="49%" alt="Ride along Corridor B, Google Earth Studio render">
</p>
<p align="center"><sub>Imagery: Google Earth (rendered in Google Earth Studio). Corridor A on the left, Corridor B on the right.</sub></p>

## My part and the team's

**Mine**, in the words of my CV:

- Built the traffic workbook and analyzed six University Parkway segments (4,212 m) with NCDOT counts.
- Found the busiest block at V/C 0.69 today, 1.38 with a lane removed, and 0.71 with the 2045 streetcar, so it can share the road.
- Proposed a five-way intersection redesign; led outreach and the schedule.
- Presentations: Reynolds Railway design reviews and stakeholder presentation (Fall 2026).

In this repository that is the three documents in [`reports/`](reports/), the two check-in slide sets in [`slides/`](slides/), the traffic slides inside Design Review 2 (slides 7 and 8), the corridor map, the route geometry and the route solver.

**The team of four**: the two design review decks are team work. Design Review 2 covers, in its own agenda, environmental and historical data, land use and zoning, traffic data, on-street parking losses, cost savings regarding the inactive NCDOT rail lines, and the ArcGIS updates. Apart from the traffic slides, both decks are credited here to the team as a whole.

## Deliverables

| Date | Deliverable | Kind | By | File |
|---|---|---|---|---|
| September 28, 2026 | Design Review 1 | Review deck, 13 slides | Team of four | [slides/design-review-1.pdf](slides/design-review-1.pdf) |
| October 21, 2026 | Technical Check-In 2: traffic workbook build-out and University Parkway (Pathway A1) traffic analysis | Written check-in, 3 pages | Mine | [reports/technical-check-in-2-traffic-workbook.pdf](reports/technical-check-in-2-traffic-workbook.pdf) |
| November 2026 | Technical Check-In 3: traffic slides | Slides, 3 | Mine | [slides/technical-check-in-3-traffic-slides.pdf](slides/technical-check-in-3-traffic-slides.pdf) |
| November 9, 2026 | Design Review 2 | Review deck, 20 slides | Team of four | [slides/design-review-2.pdf](slides/design-review-2.pdf) |
| November 17, 2026 | Technical Check-In 4: Indiana Ave / N Patterson Ave / Inverness St NE five-way intersection, analysis and recommended design | Written check-in, 5 pages | Mine | [reports/technical-check-in-4-indiana-ave-five-way.pdf](reports/technical-check-in-4-indiana-ave-five-way.pdf) |
| November 2026 | Indiana Ave Five-Way, Tech Check-In 4 | Slides, 7 | Mine | [slides/technical-check-in-4-indiana-ave-five-way-slides.pdf](slides/technical-check-in-4-indiana-ave-five-way-slides.pdf) |
| November 22, 2026 | EGR 314 Conceptual Design, individual | Written report, 4 pages | Mine | [reports/conceptual-design-individual.pdf](reports/conceptual-design-individual.pdf) |
| November 2026 | Reynolds Railway Corridor Explorer | Interactive map | Mine | [live page](https://claude.ai/artifact/L5r66M8fBkwAvu2PuxXq3G), [map/](map/) |
| November 2026 | Corridor A and Corridor B route geometry | KML, GPX, GeoJSON | Mine | [geo/](geo/) |
| November 20, 2026 | Downtown route solver | Python script | Mine | [analysis/route-solver/](analysis/route-solver/) |

Not here yet:

| Deliverable | Why |
|---|---|
| Design Report 1 (team) | Submitted in October 2026. No PDF export of the submitted copy exists yet, and the only local copy is a text conversion without its figures. It also names people outside the team. |
| Design Report 2 (team) | Still being written when this repository was assembled on December 7, 2026. |
| Final pitch deck (team) | Not settled: several versions were still being edited. |

The full list of what was held back, and why, is in [LEFT_OUT.md](LEFT_OUT.md).

## Repository layout

| Folder | What is in it |
|---|---|
| [`reports/`](reports/) | Written submissions as PDF |
| [`slides/`](slides/) | Review decks and check-in slides as PDF |
| [`map/`](map/) | Saved HTML of the corridor map and a note linking the live page |
| [`media/`](media/) | Team logo, route option maps, figures, map screenshots, ride previews, with credits |
| [`geo/`](geo/) | Corridor A and B as KML, GPX and GeoJSON |
| [`analysis/route-solver/`](analysis/route-solver/) | The downtown shortest-path solver |
| [`assets/`](assets/), [`tools/`](tools/) | The animated header of this page and the script that draws it |

## Sources and credits

- Traffic counts: NCDOT Annual Average Daily Traffic (AADT), NCDOT Traffic Survey Group.
- Methods: NCDOT Capacity Analysis Guidelines (March 2022); Highway Capacity Manual 2000, chapter 16; NCHRP Report 765 for the Furness method. Full reference lists are at the end of each document in `reports/`.
- Route geometry follows OpenStreetMap street geometry: © OpenStreetMap contributors, Open Database License.
- Corridor map imagery, as credited on the map itself: USDA NAIP and USGS The National Map; streets © OpenStreetMap; terrain from USGS 3DEP.
- Ride previews: Google Earth, rendered in Google Earth Studio.
- Image by image credits are in [media/README.md](media/README.md).

The header of this page is drawn by [`tools/build_intro.py`](tools/build_intro.py) from the logo in `media/` and the lines in `geo/`. Run `python3 tools/build_intro.py` from the repository root to rebuild it.
