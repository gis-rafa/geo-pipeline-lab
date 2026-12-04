import geopandas as gpd 
import json
path = "data/cordoba_province.gpkg"
gdf = gpd.read_file(path)
def profile(path):
    gdf = gpd.read_file(path)
    return {"crs": str(gdf.crs), "features": len(gdf), "geom_types": gdf.geom_type.unique().tolist(), "bounds": gdf.total_bounds.tolist(),"valid": int(gdf.is_valid.sum()),"epsg": gdf.crs.to_epsg()}

paths = ["data/cordoba_province.gpkg", "data/final_candidate_sites.gpkg", "data/rocha_soil_groups.gpkg"]
results = {}
for path in paths:
    results[path] = profile(path)
with open("data/profile_results.json", "w") as f:
    json.dump(results, f)
