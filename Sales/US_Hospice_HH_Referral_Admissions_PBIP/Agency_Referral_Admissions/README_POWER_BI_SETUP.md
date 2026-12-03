# US Hospice & Home Health — Referral & Admissions PBIP

## IMPORTANT: Extract the Entire ZIP First
Never double-click `Agency_Referral_Admissions.pbip` directly inside Windows ZIP preview (`AppData\Local\Temp\...zip...`).
Power BI Desktop requires the sibling `.Report` and `.SemanticModel` folders to exist extracted on disk next to the `.pbip` file.

## Contents
- `Agency_Referral_Admissions.pbip` — Power BI Project entry file
- `Agency_Referral_Admissions.Report/` — Modern PBIR 3-page report + McKinsey Navy & Cyan theme JSON
- `Agency_Referral_Admissions.SemanticModel/` — TMDL star-schema model with 22 DAX measures
- `SampleData/` — Normalized CSV tables (`FactReferrals.csv`, `DimBranch.csv`, `DimReferrer.csv`, `DimDate.csv`)

## Opening in Power BI Desktop
1. Right-click the downloaded ZIP file and click **Extract All...** (for example, to 