# Creating and Exporting a Map Layout in QGIS

This walkthrough produces a print-ready map of the store dataset, suitable
for a portfolio screenshot or PDF report.

## 1. Prepare the map canvas

1. Load `stores.geojson` as described in `qgis-import-guide.md`.
2. Add a basemap for context: **Browser panel > XYZ Tiles > OpenStreetMap**,
   then drag it into the layer panel below the `stores` layer.
3. Style the `stores` layer by category (see the import guide, step 3).
4. Zoom and pan the canvas to frame the region you want to present (e.g. a
   single city or province).

## 2. Open the Print Layout designer

1. Go to **Project > New Print Layout**.
2. Give the layout a name, e.g. `store-finder-overview`.

## 3. Add map and supporting elements

1. **Add Item > Add Map**, then drag a rectangle on the page to place the
   map frame. It will mirror the current canvas view.
2. **Add Item > Add Legend** to show category symbols.
3. **Add Item > Add Scale Bar** for spatial reference.
4. **Add Item > Add Label** for a title, e.g. "Store Locations - Toronto".
5. Use the **Item Properties** panel to adjust fonts, position, and size of
   each element.

## 4. Export the layout

1. Go to **Layout > Export as Image...** for a PNG/JPEG suitable for a
   README or portfolio page, or **Layout > Export as PDF...** for a
   print-ready document.
2. Choose a resolution (300 DPI is a good default for print quality).
3. Save the exported file into the project's `qgis/` folder if you want to
   keep it alongside the source data.

## Tips

- Use **Layer > Filter** before exporting if you only want to showcase one
  category or city (see step 5 of the import guide).
- The Heatmap renderer (import guide step 4) can be swapped in instead of
  categorized points for a density-focused layout.
