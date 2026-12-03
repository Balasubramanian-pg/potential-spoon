# Sales Cockpit: Revenue page (sample file)

A Power BI report with two versions of the same revenue page: a basic one built with standard visuals
and the default theme, and the finished one built with native visuals, the free **HTML Content** custom
visual and SVG measures. Same model, same measures. Sample data only: every company, product and person is invented.

## What's inside

| Folder / file | Purpose |
|---|---|
| `Sales Cockpit.pbip` | Open this in Power BI Desktop (Power BI Project format, PBIR + TMDL) |
| `Sales Cockpit.Report/` | Report layer: pages "Revenue" and "Revenue (basic)", bookmarks, images |
| `Sales Cockpit.SemanticModel/` | Model layer: tables, relationships, measures (with descriptions and DAX comments) |
| `data/` | Seven CSV files the model loads from (semicolon-separated, UTF-8) |

## The data model

| Table | Columns | What it is |
|---|---|---|
| Invoice Lines | OrderKey, CustomerKey, ManagerKey, ProductKey, Revenue, Invoice Date | Invoiced sales lines |
| Budget Lines | CustomerKey, ProductKey, Budget Date, Budget Amount | Plan by customer, product and month |
| Customer | CustomerKey, Customer Name, Country, Region | Customers |
| Product | ProductKey, Product Group | Products |
| Account Manager | ManagerKey, Manager Name | Account managers |
| Orders | OrderKey, Order Type | Orders and their type |
| Dat