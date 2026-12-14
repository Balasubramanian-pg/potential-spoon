# Enterprise PBIP Architect Starter

Desktop-first Power BI development with PBIP, Azure DevOps Repos, and Python quality checks.

## Repository layout

```text
enterprise-pbip-architect/
├── powerbi/
│   ├── semantic-models/
│   │   └── README.md
│   └── reports/
│       └── README.md
├── data/
│   └── sales_sample.csv
├── scripts/
│   └── validate_project.py
├── tests/
│   └── test_validate_project.py
├── azure-pipelines.yml
├── .gitignore
├── requirements-dev.txt
└── README.md
```

**Important:** Power BI Desktop must generate the real `.pbip`, `.Report`, `.SemanticModel`,
`definition.pbir`, `definition.pbism`, PBIR JSON, and TMDL files. Do not invent these
metadata files from templates. This starter deliberately provides the repository,
sample data, validation code, and pipeline; the next exercise creates valid Power BI
artifacts using Desktop.

## Prerequisites

- Power BI Desktop (current release)
- Git
- Python 3.10+
- VS Code (recommended)
- Azure DevOps project with Repos and Pipelines

## Exercise 1 — Create the first PBIP artifact

1. Open Power BI Desktop.
2. Get Data > Text/CSV and load `data/sales_sample.csv`.
3. Create a small model and report. Suggested measures:
   - `Total Revenue = SUM(Sales[Revenue])`
   - `Total Units = SUM(Sales[Quantity])`
   - `Total Cost = SUM(Sales[Cost])`
   - `Gross Margin = [Total Revenue] - [Total Cost]`
   - `Gross Margin % = DIVIDE([Gross Margin], [Total Revenue])`
4. Save As > Power BI Project (`.pbip`) under `powerbi/`.
5. In Power BI Desktop options, enable PBIR (Enhanced report format) if the setting is
   available in your installed Desktop release. Save the project again if needed.
6. Confirm the report folder contains `definition.pbir` and a `definition/` directory,
   and the model folder contains `definition.pbism` and a `definition/` directory.
7. Keep the generated folder names and relative paths intact.

## Exercise 2 — Run local validation

From the repository root:

```bash
python -m pip install -r requirements-dev.txt
python scripts/validate_project.py --root .
python -m pytest
```

The validator checks:
- JSON syntax for JSON files in Power BI project folders.
- Presence of PBIP entry points and report/model definition files when those artifacts exist.
- Basic repository hygiene.

It does **not** prove that a report renders correctly, that DAX returns correct values,
or that the semantic model can be deployed. Those require Power BI/Fabric-aware validation.

## Exercise 3 — Azure DevOps

1. Create an Azure DevOps project and an empty Git repository.
2. Clone it locally.
3. Copy this starter into the cloned repository.
4. Commit the starter and your generated PBIP artifacts.
5. Create a feature branch for each work item.
6. Require pull-request review and a successful pipeline before merging to `main`.

Example:

```bash
git switch -c feature/initial-sales-model
git add .
git commit -m "Add PBIP sales project and validation"
git push -u origin feature/initial-sales-model
```

## Architecture rule

For multiple reports sharing one semantic model, prefer a centrally governed semantic
model and thin reports connected to it. A practical Desktop-first workflow is:
- Build and publish the semantic model from its own PBIP project.
- Create each thin report by connecting to the published semantic model.
- Save each thin report as its own PBIP project.
- Keep model ownership and report ownership clear.

Do not copy the semantic model folder into every thin-report project: that creates
independent model artifacts rather than one shared governed model.

## Next milestone

Create the first valid PBIP project in Desktop, then run the validator and inspect the
actual generated TMDL and PBIR files. The following module will add schema-aware
validation, model conventions, and an Azure Pipeline quality gate.
