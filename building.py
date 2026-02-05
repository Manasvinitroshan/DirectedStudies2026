import requests
import csv
import time

# The service endpoint
base_url = "https://www.gis.hctx.net/arcgishcpid/rest/services/HCFCD/Building_Footprints_2018/MapServer/0/query"

# Output CSV file
output_file = "harris_county_buildings.csv"

# Fields we want
fields = ["OBJECTID", "centroid_lat", "centroid_lon"]

# Prepare CSV
with open(output_file, "w", newline="") as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(fields)

    # ArcGIS pagination loop
    offset = 0
    pagesize = 2000   # maxRecordCount
    has_more = True

    while has_more:
        params = {
            "where": "1=1",
            "outFields": "OBJECTID",
            "geometryPrecision": "7",
            "resultOffset": offset,
            "resultRecordCount": pagesize,
            "f": "json",
            "returnGeometry": "true",
        }

        resp = requests.get(base_url, params=params).json()

        features = resp.get("features", [])
        print(f"Fetched {len(features)} records at offset {offset}")

        if not features:
            has_more = False
            break

        for feat in features:
            geom = feat["geometry"]
            # Compute centroid
            xs = [p[0] for p in geom["rings"][0]]
            ys = [p[1] for p in geom["rings"][0]]
            centroid_lon = sum(xs) / len(xs)
            centroid_lat = sum(ys) / len(ys)

            writer.writerow([
                feat["attributes"]["OBJECTID"],
                centroid_lat,
                centroid_lon
            ])

        offset += pagesize
        time.sleep(0.5)  # courteous pause

print("CSV export complete!")