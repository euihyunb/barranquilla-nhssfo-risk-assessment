import pandas as pd
from pathlib import Path

# Load WGI political stability (2026 update)
project = Path(__file__).resolve().parent.parent
wgi = pd.read_excel(project / "data" / "raw" / "wgidataset_with_sourcedata-2026.xlsx", sheet_name="pv")

# Keep Colombia and four LAC peers
countries = ["COL", "PER", "CHL", "MEX", "BRA"]
lac = wgi[wgi["Economy (code)"].isin(countries)]

# Reshape to one row per country
table = lac.pivot(index="Economy (code)", columns="Year", values="Governance score (0-100)")
table = table[[2015, 2019, 2021, 2022, 2023, 2024, 2025]].round(1)

print(table)

# Save
table.to_csv(project / "data" / "processed" / "wgi_lac.csv")
