import requests
import csv

station = "USW00012918"
years = range(2015, 2023)
all_data = []

for year in years:
    start = f"{year}-01-01"
    end = f"{year}-12-31"
    params = {
        "dataset": "daily-summaries",
        "stations": station,
        "startDate": start,
        "endDate": end,
        "dataTypes": "PRCP",
        "format": "json"
    }
    resp = requests.get("https://www.ncei.noaa.gov/access/services/data/v1", params=params)
    all_data.extend(resp.json())

with open("precip_2015_2022.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["DATE", "STATION", "PRCP_hundredths", "PRCP_inches"])
    
    for entry in all_data:
        if "PRCP" in entry and entry["PRCP"].strip() != "":
            try:
                prcp_hundredths = int(entry["PRCP"])
                prcp_inches = prcp_hundredths / 100.0
                writer.writerow([entry["DATE"], entry.get("STATION", ""), prcp_hundredths, prcp_inches])
            except ValueError:
                # skip or log entries that aren't numeric
                continue

print("Saved to precip_2015_2022.csv")
