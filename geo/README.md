# Route geometry

The two corridors under study, as lines you can open in a map. Coordinates are WGS84, longitude then latitude.

**GitHub renders GeoJSON as an interactive map.** Click either file below and the route appears on a basemap in the browser, with no software to install:

- [`corridor-a.geojson`](corridor-a.geojson): Corridor A, University Parkway, from the Wake Forest Reynolda Campus to the wye on the inactive rail line near the Innovation Quarter
- [`corridor-b.geojson`](corridor-b.geojson): Corridor B, Reynolds Blvd, Indiana Ave and the inactive NCDOT rail line, from near campus to the same wye

## Files

| File | Format | Use it for | Points |
|---|---|---|---:|
| [`corridor-a.geojson`](corridor-a.geojson) | GeoJSON | Viewing on GitHub, web maps, QGIS, ArcGIS | 184 |
| [`corridor-a.kml`](corridor-a.kml) | KML | Google Earth, Google Earth Studio | 184 |
| [`corridor-a.gpx`](corridor-a.gpx) | GPX | GPS apps and devices | 184 |
| [`corridor-b.geojson`](corridor-b.geojson) | GeoJSON | Viewing on GitHub, web maps, QGIS, ArcGIS | 200 |
| [`corridor-b.kml`](corridor-b.kml) | KML | Google Earth, Google Earth Studio | 200 |
| [`corridor-b.gpx`](corridor-b.gpx) | GPX | GPS apps and devices | 200 |
| [`kml2geojson.py`](kml2geojson.py) | Python | Rebuilding the GeoJSON from the KML and GPX | |

The KML, GPX and GeoJSON versions of a corridor hold the same points. Each GeoJSON file is one `LineString` feature that keeps the name and description from the KML.

## Lengths

| Corridor | Length as drawn | Note |
|---|---:|---|
| A | 3.71 mi | The traffic workbook uses 3.64 mi for the same corridor. Both are preliminary. |
| B | 4.22 mi | About 2 mi of this is on the inactive rail line. Preliminary. |

"As drawn" means measured along these lines, which follow OpenStreetMap street geometry. They are planning-level sketches of an alignment, not surveyed centerlines, and they carry route geometry only: no stations, no elevation.

## Regenerate the GeoJSON

```
cd geo
python3 kml2geojson.py
```

Python 3 standard library only. The script converts every `.kml` and `.gpx` in this folder. It also writes `corridor-a-from-gpx.geojson` and `corridor-b-from-gpx.geojson`; those duplicate the KML-derived files, so they are listed in `.gitignore` and are not kept in the repository.

## Use in R or ArcGIS

- R: `sf::st_read("geo/corridor-a.geojson")`
- ArcGIS Pro: the JSON To Features tool, or add the KML with KML To Layer

## Credit

The lines follow OpenStreetMap geometry. OpenStreetMap data is available under the Open Database License: © OpenStreetMap contributors, https://www.openstreetmap.org/copyright.
