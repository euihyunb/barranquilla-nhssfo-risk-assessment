import pandas as pd
from pathlib import Path

# Load WEO October 2026 vintage
project = Path(__file__).resolve().parent.parent
weofile = project/"data"/"raw"/"dataset_2026-12-15T18_47_22.543117102Z_DEFAULT_INTEGRATION_IMF.RES_WEO_9.0.0.csv"

weo = pd.read_csv(weofile)

print(weo.shape)
print(weo.columns.tolist())

# Check how countries and indicators are labeled
col = weo[weo["COUNTRY"]== "Colombia"]

print(col.shape)
print(col[["SERIES_CODE", "INDICATOR", "SCALE", "2022"]].to_string())

# Extract country and indicator codes from SERIES_CODE
weo["ISO"] = weo["SERIES_CODE"].str.split(".").str[0]
weo["WEO Subject Code"] = weo["SERIES_CODE"].str.split(".").str[1]

# Keep Colombia with four LAC peers
countries = ["COL", "CHL", "PER", "MEX", "BRA"]
lac = weo[weo["ISO"].isin(countries)]

# Selected indicators
indicators = ["NGDP_RPCH", "PCPIPCH", "GGXWDG_NGDP", "GGXCNL_NGDP",
              "GGXONLB_NGDP", "GGR_NGDP", "BCA_NGDPD", "NGDPD"]
lac = lac[lac["WEO Subject Code"].isin(indicators)]

print(lac.shape)
print(lac[["ISO", "WEO Subject Code", "2022", "2023", "2024", "2025"]].to_string())

# Reshape years from wide to long
years = ["2015", "2016", "2017", "2018", "2019", "2020", "2021", "2022",
         "2023", "2024", "2025", "2026", "2027", "2028", "2029", "2030", "2031"]

lac_long = lac.melt(id_vars=["ISO", "WEO Subject Code"],
                    value_vars=years,
                    var_name="year",
                    value_name="value")
lac_long["year"] = lac_long["year"].astype(int)

# Reshape to a country-year panel
panel = lac_long.pivot(index=["ISO", "year"],
                       columns="WEO Subject Code",
                       values="value")
panel = panel.reset_index()

# Net interest = primary balance - overall balance
panel["interest_gdp"] = panel["GGXONLB_NGDP"] - panel["GGXCNL_NGDP"]
panel["interest_rev"] = panel["interest_gdp"] / panel["GGR_NGDP"] * 100

# Save panel
panel.to_csv(project/"data"/"processed"/"2026octweo_panel.csv", index=False)

print(panel.shape)