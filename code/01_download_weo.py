from pathlib import Path
import pandas as pd

#Load the 2023 April World Economic Outlook data
project = Path(__file__).resolve().parent.parent
weo_file = project/"data"/"raw"/"weoapr2023all.xls"

weo = pd.read_csv(weo_file, sep="\t", encoding="utf-16_le")

print(weo.head())

# Compare COL with major LAC countries
countries = ["COL", "PER", "CHL","MEX", "BRA"]
lac = weo[weo["ISO"].isin(countries)]

print(lac["ISO"].value_counts())
print(lac[["WEO Subject Code", "Subject Descriptor", "Units"]].head(44).to_string())

# Keep key indicators
indicators = ["NGDP_RPCH", "PCPIPCH", "GGXWDG_NGDP", "GGXCNL_NGDP",
              "GGXONLB_NGDP", "GGR_NGDP", "BCA_NGDPD", "NGDPD"]
lac = lac[lac["WEO Subject Code"].isin(indicators)]

print(lac[["ISO", "WEO Subject Code", "2021", "2022", "2023"]])

## Note: Columbia's gross debt in 2022 is 63.6 percent of its GDP, the second highest followed by Brazil
##       2022 Current Account deficit is 6.7 percent of its GDP, the second highest among five countries after Chile
##       Optimistic projection on 2023 --> net lending/borrowing is going down from 6.2% to 4.0% in 2023,
##       and general government revenue is going up from 27.6% in 2022 to 31.4% in 2023,
##       which is 3.8%p increase, even with -1.0% projected GDP growth.

# reshape the data from wide format to long format
years = ["2015", "2016", "2017", "2018", "2019", "2020", "2021",
         "2022", "2023", "2024", "2025", "2026", "2027", "2028"]

lac_long = lac.melt(id_vars=["ISO", "WEO Subject Code"],
                    value_vars = years,
                    var_name = "year",
                    value_name = "value")

lac_long["value"] = lac_long["value"].str.replace(",", "").astype(float)
lac_long["year"] = lac_long["year"].astype(int)

panel = lac_long.pivot(index=["ISO","year"],
                       columns= "WEO Subject Code",
                       values = "value")
panel = panel.reset_index()

print(panel.shape)
print(panel[panel["ISO"] == "COL"].to_string())

# calculating net interest burden
panel["interest_gdp"] = panel["GGXONLB_NGDP"] - panel["GGXCNL_NGDP"]
panel["interest_rev"] = panel["interest_gdp"] / panel["GGR_NGDP"] * 100

print(panel[panel["ISO"] == "COL"][["year", "interest_gdp", "interest_rev"]])
print(panel[panel["year"] == 2022][["ISO", "interest_gdp", "interest_rev"]])

# save panel
panel.to_csv(project/"data"/"processed"/"2023aprweo_panel.csv", index=False)