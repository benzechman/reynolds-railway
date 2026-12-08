#!/usr/bin/env python3
"""Convert the corridor KML and GPX files in this folder to GeoJSON (WGS84, lon/lat).
Usage: python3 kml2geojson.py            (run from geo/, standard library only)
"""
import json, pathlib, xml.etree.ElementTree as ET
KML = "{http://www.opengis.net/kml/2.2}"
GPX = "{http://www.topografix.com/GPX/1/1}"
here = pathlib.Path(__file__).resolve().parent

def from_kml(path):
    feats = []
    for pm in ET.parse(path).getroot().iter(KML + "Placemark"):
        name = pm.findtext(KML + "name", "")
        desc = pm.findtext(KML + "description", "")
        for ls in pm.iter(KML + "LineString"):
            pts = [[float(v) for v in c.split(",")[:2]] for c in ls.findtext(KML + "coordinates", "").split()]
            feats.append({"type": "Feature", "properties": {"name": name, "description": desc, "source": path.name},
                          "geometry": {"type": "LineString", "coordinates": pts}})
        for pt in pm.iter(KML + "Point"):
            c = [float(v) for v in pt.findtext(KML + "coordinates", "").strip().split(",")[:2]]
            feats.append({"type": "Feature", "properties": {"name": name, "description": desc, "source": path.name},
                          "geometry": {"type": "Point", "coordinates": c}})
    return feats

def from_gpx(path):
    feats = []
    for trk in ET.parse(path).getroot().iter(GPX + "trk"):
        name = trk.findtext(GPX + "name", "")
        for seg in trk.iter(GPX + "trkseg"):
            pts = [[float(p.get("lon")), float(p.get("lat"))] for p in seg.iter(GPX + "trkpt")]
            feats.append({"type": "Feature", "properties": {"name": name, "source": path.name},
                          "geometry": {"type": "LineString", "coordinates": pts}})
    return feats

for src in sorted(list(here.glob("*.kml")) + list(here.glob("*.gpx"))):
    feats = from_kml(src) if src.suffix == ".kml" else from_gpx(src)
    out = src.with_name(src.stem + ("" if src.suffix == ".kml" else "-from-gpx") + ".geojson")
    out.write_text(json.dumps({"type": "FeatureCollection", "features": feats}, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
    print(src.name, "->", out.name, [(f["geometry"]["type"], len(f["geometry"]["coordinates"])) for f in feats])
