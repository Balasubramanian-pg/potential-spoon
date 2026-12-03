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
1. Right-click the downloaded ZIP file and click **Extract All...** (for example, to `C:\PowerBI\Agency_Referral_Admissions`).
2. Open the extracted folder and double-click `Agency_Referral_Admissions.pbip`.
3. Go to *Home > Transform data > Edit parameters* and verify `DataFolderPath` points to your extracted `SampleData` folder (currently `C:\PowerBI\Agency_Referral_Admissions\SampleData`).
4. Click **Apply changes** to load the sample US Hospice & Home Health dataset across all 3 McKinsey-themed report pages.
