<picture><source media="(prefers-color-scheme: dark)" srcset="assets/01_intro_dark.svg"><img alt="Reynolds Railway: Winston-Salem Streetcar Study. Senior capstone, team of four, Fall 2026. For my senior capstone, my team of four is studying the feasibility of a five-station electric streetcar network linking Wake Forest's campuses, the Innovation Quarter, and healthcare hubs, with the City of Winston-Salem's Department of Transportation as our primary stakeholder. The project answers a transit system that only 1.3% of residents currently use." src="assets/01_intro_light.svg" width="100%"></picture>

<a href="https://claude.ai/artifact/L5r66M8fBkwAvu2PuxXq3G"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/02_corridors_dark.svg"><img alt="The corridors, drawn from the route geometry in this repository. Corridor A: University Pkwy, Wake Forest Reynolda Campus to the R-Line wye, 3.71 mi as drawn on the corridor map. Corridor B: Reynolds Blvd, Indiana Ave and the NCDOT R-Line, to the A + B wye, 4.22 mi as drawn on the corridor map. Station hubs: Wake Forest Reynolda Campus; The Grounds; Innovation Quarter; Union Station at Winston-Salem State University; Atrium Health Wake Forest Baptist Medical Center. Live corridor map: claude.ai/artifact/L5r66M8fBkwAvu2PuxXq3G" src="assets/02_corridors_light.svg" width="100%"></picture></a>

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/03_my_part_dark.svg"><img alt="My part. Built the traffic workbook and analyzed six University Parkway segments (4,212 m) with NCDOT counts. Found the busiest block at V/C 0.69 today, 1.38 with a lane removed, and 0.71 with the 2045 streetcar, so it can share the road. Proposed a five-way intersection redesign; led outreach and the schedule. Chart: volume to capacity on the busiest block, 0.69 today, 1.38 with a lane removed, 0.71 with the 2045 streetcar, against a line at 1.00." src="assets/03_my_part_light.svg" width="100%"></picture>

<p align="center">
  <a href="https://claude.ai/artifact/L5r66M8fBkwAvu2PuxXq3G">Live corridor map</a> |
  <a href="#what-the-project-is">The project in text</a> |
  <a href="#deliverables">Deliverables</a> |
  <a href="reports/">Reports</a> |
  <a href="slides/">Slides</a> |
  <a href="geo/">Route geometry</a> |
  <a href="analysis/route-solver/">Route solver</a> |
  <a href="Appendix-A-Meeting-Minutes/">Appendix A: Meeting Minutes</a> |
  <a href="Appendix-B-ArcGIS-Notebook-Code-and-Reference-File/">Appendix B: ArcGIS Notebook Code and Reference File</a>
</p>

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/s1_routes_dark.svg"><img alt="01 Routes. Four concepts, one carried forward. Each is built on a corridor that already exists. A, University Pkwy: 3.5 mi, reaches 3 of 3 required hubs, rank total 8, carried forward. B, Reynolds Blvd and the rail line: 4.3 mi, 2 of 3, out at step 1. C, the loop: 7.9 mi, 3 of 3, rank total 12. D, Reynolda Road: not measured, 2 of 3, out at step 1. Source: conceptual design document, Figures 1 and 2. Pixel art of the four route option maps." src="assets/s1_routes_light.svg" width="100%"></picture>
<p align="center">
  <img src="media/route-options/option-a-university-parkway.jpg" width="24%" alt="Option A: University Parkway">
  <img src="media/route-options/option-b-reynolds-blvd-rail-corridor.jpg" width="24%" alt="Option B: Reynolds Blvd and the rail corridor">
  <img src="media/route-options/option-c-the-loop.jpg" width="24%" alt="Option C: the loop">
  <img src="media/route-options/option-d-reynolda-road.jpg" width="24%" alt="Option D: Reynolda Road">
</p>
<p align="center"><sub>Options A, B, C and D, left to right, from the conceptual design work. Basemap credit: see <a href="media/README.md">media/README.md</a>.</sub></p>

<p align="center">
  <img src="media/figures/route-concepts-a-to-d.png" width="49%" alt="Four possible streetcar routes, Reynolda Campus to downtown Winston-Salem, with lengths and the required stops each one reaches">
  <img src="media/figures/two-step-route-screen.png" width="49%" alt="Two-step screen: a must-have check on reaching all three stops, then a rank on four requirements. A totals 8 and is carried forward, C totals 12, B and D are out at step 1">
</p>
<p align="center"><sub>Conceptual design document, Figures 1 and 2: the four concepts, then the two-step screen. Only the concepts that reach all three required hubs are ranked.</sub></p>

<p align="center">
  <img src="media/figures/dr2-station-hubs-and-corridors.png" width="70%" alt="Design Review 2, Figure 1: map of the proposed station hubs and the initial selected corridors, Corridor A and Corridor B, with the inactive rail line">
</p>
<p align="center"><sub>Design Review 2 (team), slide 4: "proposed station hubs and initial selected corridors". Corridor A and Corridor B are the two lines in <a href="geo/">geo/</a>.</sub></p>

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/s2_downtown_dark.svg"><img alt="02 Downtown. Which cross street. Corridor A has to cross downtown from Marshall St to Patterson Ave. Each block was graded 1 to 3 on six checks and the scores averaged by length. Cherry 2.67, 8th / MLK 2.51, 5th 2.46, 7th 2.46, 4th 2.43, chosen: lands at N Patterson, by the R-Line. Source: Design Review 2, slide 8. Pixel art of the corridor map's 3D view of the candidate streets." src="assets/s2_downtown_light.svg" width="100%"></picture>
<p align="center">
  <img src="media/figures/tc3-downtown-why-4th-street.png" width="53%" alt="Slide: Downtown, why 4th Street. Cross-town street scores out of 3">
  <img src="media/map/map-downtown-candidate-streets-3d.jpg" width="43.5%" alt="Corridor map, 3D view of downtown: the chosen route in blue and the other candidate streets in red">
</p>
<p align="center"><sub>Left: Technical Check-In 3 slides, slide 2. Right: the candidate streets on the corridor map, chosen route in blue, the others in red, the active K-Line dashed.</sub></p>

<p align="center">
  <img src="media/map/map-downtown-alternatives-panel.jpg" width="47%" alt="Corridor map, Downtown alternatives panel: eleven routes ranked by their score, Cherry St first, 4th St marked as selected in version 1, over the 3D map of downtown">
  <img src="media/figures/downtown-solver-result.png" width="51%" alt="Downtown solve: cost of each cross street at equal weights, and share of 10,000 random-weight runs won">
</p>
<p align="center"><sub>Left: the corridor map's Downtown alternatives panel. Right: the <a href="analysis/route-solver/">route solver</a> on the same crossing (conceptual design document, Figure 4). On traffic alone, 4th St never won.</sub></p>

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/s3_traffic_dark.svg"><img alt="03 Traffic. University Pkwy past The Grounds. Built the traffic workbook and analyzed six University Parkway segments (4,212 m) with NCDOT counts. Found the busiest block at V/C 0.69 today, 1.38 with a lane removed, and 0.71 with the 2045 streetcar, so it can share the road. Peak flow 23,500 times 0.100 times 0.513 divided by 0.92 is 1,311 veh/h against a capacity of 1,900 veh/h. Chart, volume to capacity: today 0.69 LOS C; 2045 mixed traffic 0.95 LOS D; one lane given to the streetcar 1.38 LOS F; 2045 with the streetcar sharing the road 0.71 LOS C; 2045 with the streetcar in its own lane 0.91 LOS D. Sources: Technical Check-In 2 and Design Review 2, slide 7." src="assets/s3_traffic_light.svg" width="100%"></picture>
<p align="center">
  <img src="media/figures/tc3-traffic-at-the-grounds.png" width="49%" alt="Slide: Traffic at the Intersections. Peak-direction V/C at The Grounds: 0.69 today, 0.95 in 2045, 0.71 with the streetcar, 1.38 with a lane removed, 0.91 in 2045 with its own lane">
  <img src="media/figures/vc-and-grade-by-block.png" width="49%" alt="Chart: Route A on University Parkway, V/C per block today and in the design year, in mixed traffic and with one lane given to the streetcar, and the grade of each block against the 6% limit">
</p>
<p align="center"><sub>Left: Technical Check-In 3 slides, slide 1. Right: conceptual design document, Figure 3, V/C and grade block by block along Route A.</sub></p>

<p align="center">
  <img src="media/figures/tc2-worked-numbers-the-grounds.png" width="62%" alt="Table from Technical Check-In 2: worked numbers for University Pkwy past The Grounds, segments A-02 and A-03, from peak-hour volume to V/C and control delay">
</p>
<p align="center"><sub>The worked numbers behind the headline, from <a href="reports/technical-check-in-2-traffic-workbook.pdf">Technical Check-In 2</a>.</sub></p>

<p align="center">
  <img src="media/map/map-the-grounds-3d.png" width="46.5%" alt="Corridor map, 3D view of University Pkwy at The Grounds with level of service markers at the signals">
  <img src="media/map/map-delay-beam-university-pkwy.png" width="51.5%" alt="Corridor map, close view of a delay marker reading LOS D, 38 s">
</p>
<p align="center"><sub>The same results on the corridor map. The map marks them PRELIMINARY and "sample LOS, not Synchro output".</sub></p>

<p align="center">
  <img src="media/map/map-the-grounds-sumo-check.jpg" width="80%" alt="Corridor map, University Pkwy past The Grounds with level of service columns at the signals and markers for intersections checked in SUMO only; banner reads sample LOS, not Synchro output">
</p>
<p align="center"><sub>University Pkwy past The Grounds on the corridor map, with the intersections the map marks "SUMO only".</sub></p>

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/s4_five_way_dark.svg"><img alt="04 Five-way intersection: Indiana Ave, N Patterson Ave and Inverness St NE on Corridor B. Proposed a five-way intersection redesign; led outreach and the schedule. Today: five legs, three signal phases on a 100 s cycle, car delay 24.6 s per vehicle (LOS C), streetcar wait 27.1 s per pass. Recommended design: four legs, two phases on a 70 s cycle, car delay 16.3 s per vehicle (LOS B), streetcar wait about 2.3 s. Screening score out of 5: simplify and square 4.30, realign to 90 degrees 3.80, roundabout 3.70, dedicated lane 3.00, signal priority only 2.90, no change 2.40. Source: Technical Check-In 4." src="assets/s4_five_way_light.svg" width="100%"></picture>
<p align="center">
  <img src="media/figures/five-way-title-corridor-b.png" width="49%" alt="Slide: Indiana Ave Five-Way, Corridor B. Route map from Reynolda Campus and a 3D view arriving at the five-way; 1.6 mi down Corridor B, 5 legs, 6,800 cars a day on Indiana Ave">
  <img src="media/figures/five-way-existing-problems.png" width="49%" alt="Slide: Existing, five problems at one signal: 39 degree skew, Inverness St, slip lane, rail gate, driveway">
</p>
<p align="center"><sub>Indiana Ave Five-Way slides 1 and 2. Imagery as credited on each slide: Esri World Imagery and Google Earth on slide 1, Bing Maps aerial on slide 2.</sub></p>

<p align="center">
  <img src="media/figures/five-way-alternatives-considered.png" width="49%" alt="Slide: Alternatives considered: signal priority only, dedicated lane, roundabout, realign to 90 degrees, with the score out of 5 for each option">
  <img src="media/figures/five-way-screening-matrix.png" width="49%" alt="Slide: Screening matrix of six options, simplify and square chosen at 4.30 out of 5">
</p>
<p align="center"><sub>Slides 3 and 4: what each other option would cost, then the weighted screening matrix. Slide 3 is drawn on the same aerial as slide 2.</sub></p>

<p align="center">
  <img src="media/figures/five-way-recommendation.png" width="62%" alt="Slide: Recommendation, simplify and square: plan on the aerial with the plaza, streetcar first, short crossings and rail tie-in">
</p>
<p align="center"><sub>Slide 5, the recommendation, on a Bing Maps aerial with the design overlay. The slide's two AI concept renders are left off here because they show people. All from the <a href="slides/technical-check-in-4-indiana-ave-five-way-slides.pdf">Technical Check-In 4 slides</a>.</sub></p>

<a href="https://claude.ai/artifact/L5r66M8fBkwAvu2PuxXq3G"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/s5_map_dark.svg"><img alt="05 The corridor map: Reynolds Railway Corridor Explorer. Both corridors in 2D and 3D, the station hubs, the traffic results by segment and intersection, and a ride along each corridor. Live corridor map: claude.ai/artifact/L5r66M8fBkwAvu2PuxXq3G. Pixel art of the map's ride view along Corridor A." src="assets/s5_map_light.svg" width="100%"></picture></a>
<p align="center">
  <img src="media/map/map-overview-3d.jpg" width="80%" alt="Corridor map, default 3D terrain view of both corridors from Reynolda Campus to downtown, with station markers and level of service chips at the signals">
</p>
<p align="center"><sub>The corridor map's default 3D view: Corridor A along University Pkwy, Corridor B along the rail line, meeting downtown. The traffic bar is marked PRELIMINARY.</sub></p>

<p align="center">
  <img src="media/map/map-reynolda-campus-station.png" width="62%" alt="Corridor map, 3D view near the Wake Forest Reynolda Campus station at the start of Corridor A">
  <img src="media/map/map-ride-view-phone.png" width="23%" alt="Corridor map on a phone: ride view along Corridor A">
</p>
<p align="center"><sub>Left: near the Reynolda Campus station, the start of Corridor A. Right: the ride view on a phone.</sub></p>

<p align="center">
  <img src="media/rides/corridor-a-ride-preview.webp" width="49%" alt="Ride along Corridor A, Google Earth Studio render">
  <img src="media/rides/corridor-b-ride-preview.webp" width="49%" alt="Ride along Corridor B, Google Earth Studio render">
</p>
<p align="center"><sub>Seven seconds of each corridor's ride-through, Corridor A on the left, Corridor B on the right.</sub></p>

<p align="center">
  <img src="media/rides/corridor-a-ride-poster.jpg" width="49%" alt="Still from the Corridor A ride: the route line in blue down University Parkway, seen from above">
  <img src="media/rides/corridor-b-ride-poster.jpg" width="49%" alt="Still from the Corridor B ride: the route line in gold along the corridor, seen from above">
</p>
<p align="center"><sub>One still frame from each ride. Imagery: Google Earth (rendered in Google Earth Studio).</sub></p>

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/s6_deliverables_dark.svg"><img alt="06 Deliverables, Fall 2026, in order: Sep 28 2026, Design Review 1, team; Oct 21 2026, Check-In 2, mine; Nov 9 2026, Design Review 2, team; Nov 17 2026, Check-In 4, mine; Nov 20 2026, Route solver, mine; Nov 22 2026, Concept design, mine. The Technical Check-In 3 slides, the corridor map and the route geometry are from November 2026. Pixel art of a streetcar line with a stop for each." src="assets/s6_deliverables_light.svg" width="100%"></picture>
<p align="center">
  <img src="media/figures/dr1-transit-challenges.png" width="49%" alt="Design Review 1, slide 3: current public transportation challenges. 1.3% of Winston-Salem residents currently use the bus system">
  <img src="media/figures/dr1-our-proposal.png" width="49%" alt="Design Review 1, slide 8: our proposal. 5 stations, campus-to-downtown corridor, CAF Urbos 3 streetcar">
</p>
<p align="center"><sub>Design Review 1 (team, September 28, 2026), slides 3 and 8: the gap, then the proposal.</sub></p>

<p align="center">
  <img src="media/figures/dr1-light-rail-vs-streetcar-table.png" width="40%" alt="Design Review 1, slide 7, Table 1: light rail against streetcar on purpose, line length, right-of-way, stop spacing, vehicle, riders, speed, curve and grade, and cost per mile">
  <img src="media/figures/dr1-system-requirements.png" width="58%" alt="Design Review 1, slide 9: system requirements under accessibility, technical requirements, environmental, and socioeconomic impacts">
</p>
<p align="center"><sub>Design Review 1, slide 7 (the comparison table only; the slide's outside photo is left off) and slide 9, the design limits.</sub></p>

<p align="center">
  <img src="media/figures/dr2-rail-reuse-track-costs.png" width="49%" alt="Design Review 2, slide 11: reusing the rail line cuts track costs by 86%. New embedded street track $13.2M, new track on the old rail bed $8.3M, rehabilitating the existing R-Line $1.9M">
  <img src="media/figures/dr2-on-street-parking-losses.png" width="49%" alt="Design Review 2, slide 9: on-street parking spots lost on each road the streetcar would use, with a map of downtown parking">
</p>
<p align="center"><sub>Design Review 2 (team, November 9, 2026), slides 11 and 9: the cost case for the old rail bed, and on-street parking losses.</sub></p>

<p align="center">
  <img src="media/figures/dr2-environmental-matrix.png" width="49%" alt="Design Review 2, Appendix B: environmental matrix scoring four corridors on flood risk, wildlife and plants, and right-of-way and impervious surface">
  <img src="media/figures/tc3-questions-for-the-panel.png" width="49%" alt="Technical Check-In 3 slides, slide 3: questions for the panel on the Wake Forest entrance, 4th St and Patterson, The Grounds, and the southern tier">
</p>
<p align="center"><sub>Left: Design Review 2, Appendix B (team). Right: the questions the Technical Check-In 3 slides put to the panel.</sub></p>

---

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

The screen runs in two steps. The requirement to reach Reynolda Campus, The Grounds and Wake Downtown (SR-01) is a gate, and only the concepts that pass it are ranked on traffic capacity kept, travel time, grade and geometry, and community and historic impact.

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

## The corridor map

**[Open the live Reynolds Railway Corridor Explorer](https://claude.ai/artifact/L5r66M8fBkwAvu2PuxXq3G)**: both corridors in 2D and 3D, the station hubs, the traffic results by segment and intersection, and a ride along each corridor. A saved copy of the page's HTML is in [`map/`](map/), with notes on what the copy does and does not include.

Each corridor also has a ride-through rendered in Google Earth Studio. Seven-second previews and a still of each are in the pictures above, under 05.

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
| December 9, 2026 | December 9, 2026 | Appendix A: Meeting Minutes (Design Report 2) | Stakeholder meeting minutes, September 2026 | Team of four | [Appendix-A-Meeting-Minutes/](Appendix-A-Meeting-Minutes/) |
| December 9, 2026 | Appendix B: ArcGIS Notebook Code and Reference File (Design Report 2) | Python scripts, ArcGIS Pro map package | Team of four | [Appendix-B-ArcGIS-Notebook-Code-and-Reference-File/](Appendix-B-ArcGIS-Notebook-Code-and-Reference-File/) |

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
| [`media/`](media/) | Team logo, route option maps, figures cut from the slides and reports, map screenshots, ride previews and stills, with credits |
| [`geo/`](geo/) | Corridor A and B as KML, GPX and GeoJSON |
| [`analysis/route-solver/`](analysis/route-solver/) | The downtown shortest-path solver |
| [`Appendix-A-Meeting-Minutes/`](Appendix-A-Meeting-Minutes/) | Appendix A of Design Report 2: minutes from the four September 2026 stakeholder meetings |
| [`Appendix-B-ArcGIS-Notebook-Code-and-Reference-File/`](Appendix-B-ArcGIS-Notebook-Code-and-Reference-File/) | Appendix B of Design Report 2: the three ArcGIS Pro notebook scripts (flood intersection, historic proximity, TDI scaling) and the reference map package (`.mpkx`) they run on |
| [`assets/`](assets/), [`tools/`](tools/) | The animated header and section openers of this page, and the two scripts that draw them |

## Sources and credits

- Traffic counts: NCDOT Annual Average Daily Traffic (AADT), NCDOT Traffic Survey Group.
- Methods: NCDOT Capacity Analysis Guidelines (March 2022); Highway Capacity Manual 2000, chapter 16; NCHRP Report 765 for the Furness method. Full reference lists are at the end of each document in `reports/`.
- Route geometry follows OpenStreetMap street geometry: © OpenStreetMap contributors, Open Database License.
- Corridor map imagery, as credited on the map itself: USDA NAIP and USGS The National Map; streets © OpenStreetMap; terrain from USGS 3DEP.
- Ride previews and stills: Google Earth, rendered in Google Earth Studio.
- Figures cut from the slides keep the imagery credits printed on them: Bing Maps aerial, Esri World Imagery and Google Earth on the Technical Check-In 4 slides.
- Image by image credits are in [media/README.md](media/README.md).

The header of this page is drawn by [`tools/build_intro.py`](tools/build_intro.py) from the logo in `media/` and the lines in `geo/`; the six section openers (01 to 06) are drawn by [`tools/build_sections.py`](tools/build_sections.py) from the numbers in the documents and pixel copies of images in `media/`. Run `python3 tools/build_intro.py` and `python3 tools/build_sections.py` from the repository root to rebuild them.
