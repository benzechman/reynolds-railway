# Design Report 2, Appendix B: ArcGIS Notebook Code and Reference File

The team's ArcGIS Pro notebook code and the reference map package behind the corridor constraint analysis in Design Report 2 (Section 2.6).

| File | What it does |
|---|---|
| [`code/01_intersecting_flood.py`](code/01_intersecting_flood.py) | Flags each `network_lines` segment that intersects a FEMA flood hazard line (`FloodZone_AE` = 1 or 0). |
| [`code/02_proximity_historic.py`](code/02_proximity_historic.py) | Flags each segment within 500 ft of a historic resource in `Historical Layers Negative` (`Hist_Negative` = 1 or 0). |
| [`code/03_scaling_tdi.py`](code/03_scaling_tdi.py) | Joins the statewide Transportation Disadvantage Index to each segment and rescales it to a 0 to 1 score (`TDI_Norm`). |
| [`reference-file/AppendixBReferenceFile.mpkx`](reference-file/AppendixBReferenceFile.mpkx) | ArcGIS Pro map package with the street and rail network (`ws_railstreets.gdb`), the flood hazard lines, and links to the TDI and historic-resource feature services. |

## How to use

1. Open `AppendixBReferenceFile.mpkx` in ArcGIS Pro.
2. Open a Python notebook in the same project with the map active.
3. Run the three scripts in order. Each one adds a field to `network_lines` and writes values inside an edit session.

The scripts use `arcpy`, which ships with ArcGIS Pro.
