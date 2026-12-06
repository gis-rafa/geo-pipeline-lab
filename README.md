# GeoData Pipeline Lab

A practical GIS and Python project focused on reading, inspecting, and documenting geospatial datasets using GeoPandas.

## Project Overview

This project is part of my learning path toward Geospatial Data Engineering.

It demonstrates how to:

- Read multiple GeoPackage and Shapefile datasets.
- Extract spatial metadata using a reusable Python function.
- Inspect Coordinate Reference Systems (CRS).
- Count features and identify geometry types.
- Calculate dataset bounding boxes.
- Check geometry validity.
- Extract EPSG codes.
- Export metadata for multiple datasets into a single JSON report.
- Read the generated JSON report back into Python.

## Technologies Used

- Python
- GeoPandas
- Pandas
- Shapely
- JSON
- pathlib

## Project Structure

```text
geo-pipeline-lab/
|
|-- data/
|   |-- cordoba_province.gpkg
|   |-- final_candidate_sites.gpkg
|   |-- rocha_soil_groups.gpkg
|   |-- gadm40_ESP_2.shp
|   |-- gadm40_ESP_2.shx
|   |-- gadm40_ESP_2.dbf
|   |-- gadm40_ESP_2.prj
|   |-- gadm40_ESP_2.cpg
|   |-- profile_results.json
|
|-- src/
|   |-- geoprofile.py
|
|-- README.md
```

## Output Example

The pipeline generates a JSON report containing metadata for each dataset.

Each dataset profile includes:

- CRS
- Feature count
- Geometry types
- Bounding box
- Number of valid geometries
- EPSG code

## How to Run

Run the script from the project directory:

```bash
python src/geoprofile.py
```

The generated report is saved to:

```text
data/profile_results.json
```

## Current Progress

- [x] Read GeoPackage datasets.
- [x] Read Shapefile datasets.
- [x] Extract spatial metadata.
- [x] Check geometry validity.
- [x] Extract EPSG codes.
- [x] Process multiple datasets using one reusable function.
- [x] Export results to JSON.
- [x] Read and verify the generated JSON report.

## Author

GIS and Geospatial Data Engineering learner.