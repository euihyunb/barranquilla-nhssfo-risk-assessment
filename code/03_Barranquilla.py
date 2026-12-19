import pandas as pd
from pathlib import Path

# Load DNP municipal cash-basis fiscal data (OEC), 2000-2024
project = Path(__file__).resolve().parent.parent
oec = pd.read_excel(project / "data" / "raw" / "HistoricoOEC_Con_SGR_Para_Municipios_Periodo_2000_2024.xlsx", header=16)

print(oec.shape)
print(oec.columns.tolist())
print(oec.head())

# Look up municipality codes by name
names = "Barranquilla|Bogot|Medell|Cali|Cartagena"
match = oec[oec["Entidad"].str.contains(names, case=False, na=False)]

print(match[["Código Municipio", "Entidad", "Departamento"]].drop_duplicates())

# Keep Barranquilla and four peer cities (DANE municipality codes)
cities = [8001, 11001, 5001, 76001, 13001]
city = oec[oec["Código Municipio"].isin(cities)]

# Check the tax mix in 2021
baq = oec[(oec["Código Municipio"] == 8001) & (oec["Año"] == 2021)]

print(baq[["Ingresos tributarios", "Predial", "Industria y comercio"]])
print(baq["Predial"] / baq["Ingresos tributarios"] * 100)
print(baq["Industria y comercio"] / baq["Ingresos tributarios"] * 100)

# Rename varables to English
city = city.rename(columns={
    "Código Municipio": "code",
    "Año": "year",
    "Ingresos Totales": "revenue",
    "Ingresos Corrientes": "current_revenue",
    "Ingresos tributarios": "tax_revenue",
    "Transferencias corrientes de nivel nacional": "transfers_current",
    "Transferencias nacionales": "transfers_capital",
    "GASTOS TOTALES": "expenditure",
    "Intereses de la deuda pública": "interest",
    "Desahorro/Ahorro corriente": "current_balance",
    " Déficit o Superávit Total ": "overall_balance",
    "Crédito neto": "net_borrowing"})

# Keep selected variables
city = city[["code", "year", "revenue", "current_revenue", "tax_revenue",
             "transfers_current", "transfers_capital", "expenditure",
             "interest", "current_balance", "overall_balance", "net_borrowing"]]

# Add city names
city["city"] = city["code"].map({8001: "Barranquilla", 11001: "Bogota",
                                 5001: "Medellin", 76001: "Cali", 13001: "Cartagena"})

print(city["city"].value_counts())
print(city[(city["city"] == "Barranquilla") & (city["year"] >= 2015)].to_string())

# Fiscal ratios
city["transfer_share"] = (city["transfers_current"] + city["transfers_capital"]) / city["revenue"] *100
city["balance_rev"] = city["overall_balance"]/city["revenue"]*100

# Operating savings before interest
city["operating_savings"] = city["current_balance"] + city["interest"]
city["interest_savings"] = city["interest"] / city["operating_savings"]*100

# save panel
city.to_csv(project/"data"/"processed"/"oec_city_panel.csv", index=False)

ratio = ["city", "year", "transfer_share", "balance_rev", "interest_savings"]
print(city[city["year"] == 2021][ratio].to_string())
print(city[(city["city"] == "Barranquilla") & (city["year"] >= 2015)][ratio].to_string())


print(city[(city["code"] == 8001) & (city["year"] == 2024)][["current_revenue"]])
