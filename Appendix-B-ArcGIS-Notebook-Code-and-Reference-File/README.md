# Appendix B: ArcGIS Notebook Code and Reference File

Appendix B of the Reynolds Railway Design Report 2 (EGR 314, Wake Forest University, December 9, 2026).

The corridor screening scores every street and rail segment between the Reynolda Campus and downtown Winston-Salem against the project's constraints (Section 2.6 of the report). These three ArcGIS Pro notebook scripts write those constraint values onto the `network_lines` layer: whether a segment crosses a FEMA flood hazard line, whether it lies within 500 ft of a historic resource, and how transportation-disadvantaged the area around it is. The reference map package holds the network and layers the scripts run on, so anyone with ArcGIS Pro can rerun the analysis.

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
