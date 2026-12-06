import json
from pathlib import Path

import geopandas as gpd


def profile_dataset(file_path):
    gdf = gpd.read_file(file_path)

    return {
        "crs": str(gdf.crs),
        "feature_count": len(gdf),
        "geometry_types": gdf.geom_type.unique().tolist(),
        "bbox": gdf.total_bounds.tolist(),
        "valid_geometries": int(gdf.is_valid.sum()),
        "epsg": gdf.crs.to_epsg() if gdf.crs else None
    }


project_root = Path(__file__).resolve().parent.parent
data_dir = project_root / "data"

dataset_paths = [
    data_dir / "cordoba_province.gpkg",
    data_dir / "final_candidate_sites.gpkg",
    data_dir / "rocha_soil_groups.gpkg",
    data_dir / "gadm40_ESP_2.shp"
]

print(dataset_paths)
results = {}

for dataset_path in dataset_paths:
    profile = profile_dataset(dataset_path)
    results[dataset_path.name] = profile

print(results)
output_path = data_dir / "profile_results.json"

with open(output_path, "w", encoding="utf-8") as file:
    json.dump(results, file, indent=4)

print("JSON report saved:", output_path)
with open(output_path, "r", encoding="utf-8") as file:
    saved_results = json.load(file)

print("Number of datasets:", len(saved_results))
print("Saved dataset names:", list(saved_results.keys()))
