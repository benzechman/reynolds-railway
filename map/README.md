# Corridor map

**Live page: https://claude.ai/artifact/L5r66M8fBkwAvu2PuxXq3G**

The Reynolds Railway Corridor Explorer is the interactive map of the study: Corridor A and Corridor B in 2D and 3D, the station hubs, the traffic results by segment and intersection for the existing, 2045 no-build and 2045 build cases, and a ride along each corridor. Use the live page. It is the working version.

## What is saved here

[`index.html`](index.html) is the HTML of the live page as it stood on December 7, 2026 (page version `1794712396-221d`, about 1.2 MB). It holds the whole program and the workbook snapshot the map draws from: the segment and intersection tables, the corridor geometry, the station and landmark notes, and the map, 3D and ride code.

It is a record of the source, not a working offline copy:

- The live page also serves 460 other files (aerial image tiles, terrain tiles, place photos, organization logos and two ride videos, about 45 MB) that are not copied here. Opened from this folder, the page has no imagery behind it.
- It loads Leaflet 1.9.4 and three.js r128 from a public CDN, and web fonts from Google Fonts.
- Five range dashes in legend labels were rewritten as "to" in this copy. Nothing else was changed.
- The page links to the team's traffic workbook on Google Sheets and names the analyst of each corridor by first name, as on the live page.

## Credits shown on the map

Imagery: USDA NAIP and USGS The National Map. Streets: © OpenStreetMap contributors. Terrain: USGS 3DEP. Walksheds and 3D buildings: OpenStreetMap paths and footprints, heights approximate. Photos and logos: Wikimedia Commons, credited per item inside the page. Ride videos: Google Earth, rendered in Google Earth Studio.

## Screenshots

Five screenshots of the map are in [`../media/map/`](../media/map/).
