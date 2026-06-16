# Importing Store Data into QGIS

This guide covers loading the generated store dataset into QGIS for further
geospatial analysis, styling, and map production.

## 1. Import stores.geojson

1. Open QGIS and create a new project.
2. Go to **Layer > Add Layer > Add Vector Layer**.
3. Under **Source**, browse to `qgis/stores.geojson` and click **Add**.
4. The layer will load as a point layer named `stores`, with one feature per
   store and attributes for `storeName`, `category`, `address`, `city`,
   `province`, `rating`, `openingHours`, and `servicesAvailable`.

Alternatively, drag `stores.geojson` directly from a file browser into the
QGIS Layers panel.

## 2. Import stores.csv (optional)

`qgis/stores.csv` contains the same records as plain tabular data with
`latitude`/`longitude` columns. To load it as a point layer instead of the
GeoJSON:

1. **Layer > Add Layer > Add Delimited Text Layer**.
2. Browse to `qgis/stores.csv`.
3. Set **File Format** to CSV.
4. Under **Geometry Definition**, choose **Point coordinates** and set the
   X field to `longitude` and the Y field to `latitude`.
5. Set the layer CRS to `EPSG:4326 - WGS 84`.
6. Click **Add**.

## 3. Style points by category

1. Right-click the `stores` layer and choose **Properties > Symbology**.
2. Change the symbol type from **Single Symbol** to **Categorized**.
3. Set **Value** to the `category` field and click **Classify**.
4. QGIS generates one symbol per category (Grocery, Pharmacy, Electronics,
   etc.). Double-click any entry to customize its color or marker shape.
5. Click **Apply** to preview the styled map.

## 4. Create a heatmap

1. Right-click the `stores` layer and choose **Properties > Symbology**.
2. Change the renderer type to **Heatmap**.
3. Adjust **Radius** (start around 20-30 px) to control how clustered points
   blend together.
4. Optionally set a **Color ramp** (e.g. Spectral or Viridis) for better
   contrast.
5. Use the **Rendering quality** slider if the heatmap looks pixelated.

For a more configurable heatmap, use **Processing Toolbox > Heatmap (Kernel
Density Estimation)**, which writes the result as a new raster layer that can
be styled independently.

## 5. Filter by category or city

1. Right-click the `stores` layer and choose **Filter...** (or open the
   attribute table and use **Select features using an expression**).
2. Use an expression such as:
   - By category: `"category" = 'Pharmacy'`
   - By city: `"city" = 'Toronto'`
   - Combined: `"category" = 'Grocery' AND "city" = 'Vancouver'`
3. Click **OK** to apply the filter. Only matching features will be shown on
   the map and in the attribute table.
4. Clear the filter by reopening the dialog and removing the expression.

## 6. Export a map layout

See `qgis/sample-map-layout.md` for a step-by-step walkthrough of composing
and exporting a print-ready map layout from this layer.
