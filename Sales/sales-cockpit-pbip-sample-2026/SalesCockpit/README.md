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
| Date | Date, Year, Month Start | Calendar |

The tables `Sales` (all measures), `Comparison`, `Date Window`, `Ranking Customers` and `Ranking Products`
hold the logic of the page. The last four are disconnected tables that drive the switches.

## Open it

1. Unzip to the root of your `C:` drive so you get `C:\SalesCockpit\Sales Cockpit.pbip`. The data
   folder is then exactly where the model expects it (`C:\SalesCockpit\data`) and Refresh works
   without any change. Any other location works too, see below.
2. Double-click `Sales Cockpit.pbip`. Power BI Desktop 2.157 or later is required
   (Power BI Project files must be enabled: *File > Options > Preview features > Power BI Project (.pbip) save option*).
3. The report opens with data already loaded.

## Refresh the data (optional)

The model reads the CSVs through one parameter, `DataFolder`, which ships as `C:\SalesCockpit\data`.
If you unzipped somewhere else:

1. *Home > Transform data > Edit parameters*
2. Set `DataFolder` to the full path of your `data` folder
3. *Refresh*

## How the finished page is built

| Element | Technique |
|---|---|
| KPI cards (Revenue, Customers, Regions, Product groups) | One measure per card returns a complete HTML/SVG string, rendered by the **HTML Content** visual |
| Bullet bars in the ranking tables | Measure returns an SVG data URL, shown in an image column of a matrix |
| Trend chart | Native line chart, three series: actual, plan, prior year |
| Deviation chart | Native column chart, colour bound to a measure |
| Titles and subtitles | Every title is a measure: they change with the slicers |
| Filter panel | Bookmarks + buttons; chips turn green when a filter is active |

The comparison base (Plan / Prior year) and the Top / Bottom switches are disconnected tables:
no relationships, the measures read the selection.

## Measures

All measures live in the `Sales` table, grouped in numbered display folders from base measures
to page-specific text measures. Each one has a description (hover in the field list) and a
comment block at the top of the DAX:

- `WHAT`: what the measure returns
- `HOW`: the mechanism, where it is not obvious
- `ADAPT`: what to change to point it at your own column, measure or field

The HTML cards are split into named variables (`Header`, `Ring`, `RowBest`, `Sparkline`, ...) that
are concatenated at the end: copy one card, change the variables on top, keep `[KPI Card Frame]`.

The "as of" date of the whole report is `[Anchor Date]`, fixed to 15 Sep 2026 because the sample
data is static. Actuals run up to this day, plan and prior year are cut to the same window.
Replace it with `TODAY()` when you connect live data.

---
Built by Lukas Reese · lukasreese.com
