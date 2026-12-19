import pandas as pd
from pathlib import Path

# Load the data
project = Path(__file__).resolve().parent.parent
rsui_data = project/"data"/"raw"/"dataset_2026-12-17T19_10_49.918661421Z_DEFAULT_INTEGRATION_IMF.WHD_RSUI_1.0.0.csv"

rsui = pd.read_csv(rsui_data)

print(rsui.shape)
print(rsui.head())

#Extract Country ISO and Series Code
rsui["ISO"] = rsui["SERIES_CODE"].str.split(".").str[0]
rsui["series_code"] = rsui["SERIES_CODE"].str.split(".").str[1]

#keep colombia
col = rsui[rsui["ISO"] == "COL"]

print(col.shape)
print(col[["series_code"]].to_string())
print(rsui.columns[-7:-2].tolist())

# Reshape months from wide to long
months = [c for c in rsui.columns if "-M" in c]

col_long = col.melt(id_vars=["series_code"],
                    value_vars=months,
                    var_name="month",
                    value_name="value")

# Reshape to one row per month
panel = col_long.pivot(index="month", columns="series_code", values="value")
panel = panel.reset_index()

print(panel.shape)
print(panel.head())

# Save panel
panel.to_csv(project/"data"/"processed"/"rsui_col.csv",index=False)

# Keep Jan 2015 to April 2023 for the main note
main = panel[(panel["month"] >= "2015-M01") & (panel["month"] <= "2023-M04")]

print(main.shape)
print(main["HEADLINE"].mean())
print(main[main["EVENT"] == 1])
print(main[(main["month"] >= "2021-M01") & (main["month"] <= "2021-M12")])

# May 2023 onward for the ex-post review
post = panel[panel["month"] >= "2023-M05"]

print(post.shape)
print(post["HEADLINE"].mean())
print(post[post["EVENT"] == 1])