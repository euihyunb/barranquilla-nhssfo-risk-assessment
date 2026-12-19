# Barranquilla NH-SSFO Guarantee: Country and Sub-Sovereign Risk Assessment

An independent re-assessment of the country and sub-sovereign risk behind MIGA's
Non-Honoring of Sub-Sovereign Financial Obligations (NH-SSFO) guarantee for the
Distrito de Barranquilla, Colombia.

**Disclaimer.** This is an independent analysis prepared as a writing sample.
It is not affiliated with, reviewed by, or endorsed by MIGA or the World Bank Group,
and it does not represent their views. It uses only publicly available information.

**The note:** [Bae_Euihyun_Writing_Sample_Barranquilla_NHSSFO_Risk_Assessment.pdf](note/Bae_Euihyun_Writing_Sample_Barranquilla_NHSSFO_Risk_Assessment.pdf)

## Why this project

MIGA's Board approved NH-SSFO guarantees for commercial loans to Barranquilla on
April 26, 2023, and MIGA signed them in May 2025 and July 2026. Because the guarantee
could run for up to 11 years, its risk depends on both the city and the sovereign.

I wanted to practice the kind of assessment a risk officer would write at approval,
and then test it. The project asks two questions:

1. What would a risk assessment have concluded using only information that was
   public on April 26, 2023?
2. How did that assessment hold up against what happened by December 2026?

## What the note covers

- Sections 1 to 7 are written as of April 26, 2023: political risk; macro and fiscal
  risk; external, transfer, and exchange rate risk; sovereign willingness and ability
  to pay; Barranquilla's finances; and the guarantee's risks and mitigants.
- Section 8 is an ex-post review of 2023 to 2026, including a checkpoint at the first
  signing in May 2025.
- Colombia is compared with Brazil, Chile, Mexico, and Peru. Barranquilla is compared
  with Bogota, Medellin, Cali, and Cartagena.

All findings and interpretation are in the note. Every figure in the note is cited in
its endnotes.

## Repository structure

```
code/
  01_download_weo.py      WEO April 2023: Colombia and peers, 2015 to 2028
  02_weo_latest.py        WEO October 2026: same variables, for the ex-post review
  03_Barranquilla.py      DNP municipal cash operations: five-city fiscal ratios
  04_RSUI_data.py         IMF Reported Social Unrest Index: Colombia, monthly
  05_wgi_data.py          World Bank governance scores: five countries
  06_charts.py            Charts used in the note
data/
  processed/              Cleaned panels and hand-collected tables
note/
  chart/                  Charts used in the note
                          The note (PDF)
```

## Data used in the code

| Data | Source | Vintage |
|---|---|---|
| Macro and fiscal projections | IMF, World Economic Outlook Database | April 2023 |
| Macro and fiscal outturns | IMF, World Economic Outlook, IMF Data portal | October 2026 |
| Five-city fiscal accounts | DNP, Operaciones Efectivas de Caja municipales 2000 to 2024 | Downloaded December 2026 |
| Social unrest | IMF, Reported Social Unrest Index, IMF Data portal | Accessed December 17, 2026 |
| Governance | World Bank, Worldwide Governance Indicators | 2026 update |
| Barranquilla debt and projections (hand-collected) | Barranquilla, Marco Fiscal de Mediano Plazo 2023 to 2032, 2025 to 2034, and 2026 to 2035 | Table and PDF page recorded for each value |

Raw downloads are not included because of size and differing redistribution terms.
To rerun the code, download them from the sources above into a data/raw/ folder.

**Vintage note.** The note's main sections are written as of April 2023, but RSUI, WGI,
and the DNP city panel come from later releases, so some historical values may have
been revised after the assessment date.

## How to run

Python 3 with pandas, matplotlib, and openpyxl. Download the raw data into data/raw/
and run the scripts in code/ in numerical order.

## Author

Euihyun Bae · [euihyunb@gmail.com](mailto:euihyunb@gmail.com)