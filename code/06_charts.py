import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Load panel data
project = Path(__file__).resolve().parent.parent
processed = project/"data"/"processed"
old = pd.read_csv(processed/"2023aprweo_panel.csv")
new = pd.read_csv(processed/"2026octweo_panel.csv")

# Chart 1: Primary balance, projection vs. outcome
col_old = old[(old["ISO"] == "COL") & (old["year"] >= 2022)]
col_new = new[(new["ISO"] == "COL") & (new["year"] <= 2025)]

plt.figure(figsize = (8,4.5))
plt.plot(col_new["year"], col_new["GGXONLB_NGDP"], color = "#257de0", linewidth=2, label = "Oct 2026 WEO")
plt.plot(col_old["year"], col_old["GGXONLB_NGDP"], color="#f47230", linewidth=2, linestyle="--", label="Apr 2023 WEO projection")
plt.axhline(0, color="gray", linewidth=1)

plt.axvline(2023, color="gray", linewidth=1, linestyle=":")
plt.text(2023.1, -4.4, "MIGA Board Approval \n(April 2023)", fontsize=9, color="black")

plt.title("Colombia: Primary Balance (% of GDP)")
plt.legend(frameon=False)
plt.figtext(0.1, 0.01, "Source: IMF World Economic Outlook, April 2023 and October 2026. General Government",
            fontsize = 8, color = "dimgray")
plt.savefig(project/"note"/"chart"/"chart1_primary_balance.png",dpi=200)
plt.show()

# Chart 2: Government Debt, Colombia vs LAC peers (April 2023 vintage)
names = {"COL":"Colombia", "BRA":"Brazil", "MEX":"Mexico", "CHL":"Chile", "PER":"Peru"}

plt.figure(figsize = (8,4.5))
for iso in ["BRA", "MEX", "CHL", "PER", "COL"]:
    data = old[(old["ISO"] == iso) & (old["year"] <= 2022)]
    last = data[data["year"] ==2022]["GGXWDG_NGDP"].iloc[0]

    if iso == "COL":
        plt.plot(data["year"], data["GGXWDG_NGDP"],color="#257de0", linewidth=2.5)
        plt.text(2022.1, last, names[iso], va="center", fontweight="bold")

    else:
        plt.plot(data["year"], data["GGXWDG_NGDP"], color="darkgray", linewidth=1.5)
        plt.text(2022.1, last, names[iso], va="center")

plt.xlim(2014.7, 2023.2)
plt.title("General Government Gross Debt (% of GDP)")
plt.figtext(0.1,0.01, "Source: IMF World Economic Outlook, April 2023.", fontsize = 8, color = "dimgray")

plt.savefig(project/"note"/"chart"/"chart2_government_debt.png",dpi=200)
plt.show()

# Chart 3: Net interest-to-revenue, Colombia vs LAC peers (April 2023 Vintage)
label_y = {"MEX": 17.6, "BRA": 15.9, "COL": 14.2, "PER":6.1, "CHL": -1.4}

plt.figure(figsize = (8,4.5))
for iso in ["BRA", "MEX", "CHL", "PER", "COL"]:
    data = old[(old["ISO"] == iso) & (old["year"] <= 2022)]

    if iso == "COL":
        plt.plot(data["year"], data["interest_rev"], color="#257de0", linewidth=2.5)
        plt.text(2022.1, label_y[iso], names[iso], va="center", fontweight="bold")

    else:
        plt.plot(data["year"], data["interest_rev"], color="darkgray", linewidth=1.5)
        plt.text(2022.1, label_y[iso], names[iso], va="center")

plt.axhline(0, color="gray", linewidth=1)
plt.xlim(2014.7, 2023.2)
plt.title("General Government Net Interest (% of Revenue)")
plt.figtext(0.1, 0.01, "Source: IMF World Economic Outlook, April 2023. Net interest = primary balance minus overall balance",
            fontsize = 8, color = "dimgray")

plt.savefig(project/"note"/"chart"/"chart3_net_interest.png",dpi=200)
plt.show()

# Chart 4: Barranquilla debt-to-current revenue vs legal limit
debt = pd.read_csv(processed/"barranquilla_debt.csv")
city = pd.read_csv(processed/"oec_city_panel.csv")

# keep year-end figures
debt = debt[debt["date"].str[5:]=="12"]
debt["year"] = debt["date"].str[:4].astype(int)

# City-reported ratio and the city's October 2022 projection
reported = debt[(debt["item"] == "debt_to_adjusted_current_revenue") & (debt["status"]=="actual")]
projected = debt[(debt["item"] == "debt_to_adjusted_current_revenue") & (debt["document"] == "MFMP 2023-2032") & (debt["status"]=="projection")]

# Same debt divided by current revenue from DNP
dnp = debt[(debt["item"] == "total_debt") & (debt["status"] == "actual")]
dnp = dnp.merge(city[city["city"] == "Barranquilla"], on="year")
dnp["ratio"] = dnp["value"] / dnp["current_revenue"] * 100

print(dnp[["year", "value", "current_revenue", "ratio"]])

plt.figure(figsize = (8,4.5))
plt.plot(projected["year"], projected["value"], color="#f47230", linewidth=2, linestyle="--", marker="o", label="City projection (October 2022)")
plt.plot(reported["year"], reported["value"], color="#257de0", linestyle="none", marker="o", markersize =9, label="City-reported ratio")
plt.plot(dnp["year"], dnp["ratio"], color="dimgray", linewidth=2, marker="s", label="Recalculated with DNP current revenue")

plt.axhline(100, color="black", linewidth=1, linestyle=":")
plt.text(2020.8, 93, "Legal Limit (100%)", fontsize=9)

plt.ylim(60, 220)
plt.xticks([2021, 2022, 2023, 2024, 2025, 2026])
plt.title("Barranquilla: Debt-to-Current Revenue Ratio (%)")
plt.legend(frameon=False)
plt.figtext(0.1, 0.01, "Source: Barranquilla MFMP 2023-2032 and 2025-2034; DNP. Year-end debt. No 2022 year-end figure in these documents.", fontsize=8, color="dimgray")

plt.savefig(project/"note"/"chart"/"chart4_barranquilla_debt.png",dpi=200)
plt.show()