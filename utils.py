import geopandas as gpd
import osmnx as ox


def preprocess_territory(place: str = "Городской округ Сыктывкар") -> gpd.GeoDataFrame:
    """Territory Preprocessing
    Get territory boundaries, calc area in local crs"""

    territory_gdf = ox.geocode_to_gdf(place)

    local_crs = territory_gdf.estimate_utm_crs()
    territory = territory_gdf.to_crs(local_crs)

    territory["area_m2"] = territory.geometry.area
    territory["is_city"] = True
    useful_columns = [
        c for c in ["name", "is_city", "area_m2", "geometry"] if c in territory.columns
    ]
    territory = territory[useful_columns]
    return territory
