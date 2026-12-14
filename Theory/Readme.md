Excellent. Then we'll skip the basics of Power BI, DAX, relationships, and report building.

We'll approach PBIP from the perspective of an **enterprise Power BI developer / BI architect**.

The objective is not simply to learn how to save a PBIX as PBIP. It's to understand how to build, maintain, automate, test, review, and deploy Power BI projects using software engineering principles.

# **Advanced PBIP engineering curriculum**

Here's the roadmap we'll follow.

| Module | Subject            | What you'll master                                   |
| ------ | ------------------ | ---------------------------------------------------- |
| 1      | PBIP architecture  | Project internals and file formats                   |
| 2      | TMDL deep dive     | Semantic model as source code                        |
| 3      | PBIR deep dive     | Programmatic report development                      |
| 4      | Git engineering    | Branching, diffs, merging                            |
| 5      | Model automation   | TOM, scripting and metadata generation               |
| 6      | Testing            | DAX, model and report validation                     |
| 7      | CI/CD              | Automated builds and deployments                     |
| 8      | Fabric integration | Workspaces, Git integration and deployment pipelines |
| 9      | Governance         | Security, reusable models and enterprise standards   |
| 10     | Capstone           | Build an enterprise-grade PBIP solution              |

Let's start with the architecture, because understanding the internals is what separates someone who uses PBIP from someone who engineers with it.

# **Module 1 — PBIP architecture**

## **1.1 Understand the architecture**

The most important architectural distinction is that a PBIP project separates two independently managed artifacts:

- Report definition.
- Semantic model definition.

**Power BI Project**

SalesAnalytics.pbip

**Report**

PBIR

Pages

Visual containers

Visual configurations

Bookmarks

Filters

**Semantic model**

TMDL

Tables

Measures

Relationships

Partitions

Roles

**Power BI Desktop / Power BI Service**

Consumes and executes the definitions

An important architectural point: the semantic model is not the same thing as the underlying data.

For example, a semantic model may contain a table called `FactSales`, but its actual data can be sourced from SQL Server, a data warehouse, a lakehouse, or another supported source.

The project definitions describe how Power BI interprets and presents the data.

## **1.2 Understand the actual file structure**

Let's look at a more realistic enterprise project.

```
EnterpriseSales/
│
├── EnterpriseSales.pbip
│
├── Sales.Report/
│   ├── definition.pbir
│   ├── definition/
│   │   ├── report.json
│   │   ├── version.json
│   │   ├── pages/
│   │   │   ├── pages.json
│   │   │   ├── Executive/
│   │   │   │   ├── page.json
│   │   │   │   └── visuals/
│   │   │   └── Regional/
│   │   │       ├── page.json
│   │   │       └── visuals/
│   │   └── bookmarks/
│   └── StaticResources/
│
├── Sales.SemanticModel/
│   ├── definition.pbism
│   ├── definition/
│   │   ├── database.tmdl
│   │   ├── model.tmdl
│   │   ├── relationships.tmdl
│   │   ├── expressions.tmdl
│   │   └── tables/
│   │       ├── FactSales.tmdl
│   │       ├── DimProduct.tmdl
│   │       ├── DimCustomer.tmdl
│   │       └── DimDate.tmdl
│   └── .pbi/
│
└── .gitignore
```

This is an illustrative layout, not a mandatory fixed structure.

There are some important details here.

**First:** `.pbip` is an optional entry point. You can also open the report through `definition.pbir`.

**Second:** `definition.pbir` connects the report to its semantic model. The connection can use a relative path (`byPath`) or a connection string (`byConnection`).

**Third:** PBIP supports TMDL as well as the older TMSL model representation, and PBIR as well as PBIR-Legacy report representation.

For modern source-controlled development, I would standardize on TMDL + PBIR unless a compatibility requirement dictates otherwise.

Sources: [Report folder specification](https://learn.microsoft.com/en-us/power-bi/developer/projects/projects-report?utm_source=chatgpt.com) · [Semantic model folder specification](https://learn.microsoft.com/en-us/power-bi/developer/projects/projects-dataset?utm_source=chatgpt.com).

## **1.3 The most important architectural concept: separation of concerns**

Suppose your company has:

- One certified Sales semantic model.
- One Executive report.
- One Regional Sales report.
- One Sales Operations report.

You don't necessarily need three separate semantic models.

You can have multiple reports connected to the same model.

**Sales semantic model**

Shared business definitions and measures

Executive

Report

Regional

Report

Operations

Report

This is a much more scalable architecture than duplicating business logic across reports.

It also creates a useful distinction:

- Semantic model developers own data definitions and calculations.
- Report developers own report experiences.
- Platform engineers own deployment and operational workflows.

This separation is especially important when designing enterprise BI teams.

## **1.4 PBIP versus Fabric Git integration**

These two are related, but not identical.

| PBIP + Git                          | Fabric Git integration                               |
| ----------------------------------- | ---------------------------------------------------- |
| Local project development           | Workspace-to-repository synchronization              |
| Developer controls local files      | Fabric manages workspace synchronization             |
| Can use VS Code and external tools  | Works through Fabric workspace integration           |
| Git operations are developer-driven | Git operations are available in the Fabric workspace |

An important nuance: Fabric Git integration can synchronize item definitions without requiring a `.pbip` entry-point file.

The actual report and semantic model definitions are what matter.

Documentation: [PBIP overview](https://learn.microsoft.com/en-us/power-bi/developer/projects/projects-overview?utm_source=chatgpt.com).

# **Module 2 — TMDL engineering**

This is where I want you to spend considerable time.

For advanced PBIP work, TMDL is arguably the most important skill.

## **2.1 Understand TMDL as a model definition language**

Let's take a business requirement:

> The organization wants a sales semantic model with revenue, gross margin, and year-over-year growth calculations.

You might already know how to create these in Power BI.

But as a PBIP developer, you should be able to define and maintain them through source files.

For example, a simplified TMDL table definition:

```
table FactSales

    measure 'Total Revenue' =
        SUM(FactSales[Revenue])
        formatString: '#,##0.00'

    measure 'Total Quantity' =
        SUM(FactSales[Quantity])
        formatString: '#,##0'

    measure 'Gross Margin' =
        [Total Revenue] - [Total Cost]
        formatString: '#,##0.00'

    column Revenue
        dataType: decimal
        formatString: '#,##0.00'

    column Quantity
        dataType: int64

    column TotalCost
        dataType: decimal
```

This illustrates the structure; a production model must also define the appropriate source, partitions, table metadata, and other required properties.

### **2.2 Understand TMDL object hierarchy**

A semantic model has a hierarchy of objects.

```
Database / Model
│
├── Tables
│   ├── Columns
│   ├── Measures
│   ├── Hierarchies
│   ├── Partitions
│   └── Calculation Items
│
├── Relationships
│
├── Roles
│
├── Perspectives
│
├── Expressions
│
└── Cultures
```

Let's examine the objects that matter most.

| Object             | Advanced use                    |
| ------------------ | ------------------------------- |
| Tables             | Organize business entities      |
| Measures           | Centralize business logic       |
| Columns            | Control data types and metadata |
| Partitions         | Manage storage and refresh      |
| Relationships      | Define filter propagation       |
| Roles              | Implement row-level security    |
| Expressions        | Reuse Power Query logic         |
| Calculation groups | Standardize time intelligence   |
| Perspectives       | Create focused model views      |

### **2.3 TMDL and DAX are separate layers**

Consider:

```
Revenue Growth % =
DIVIDE(
    [Total Revenue] - [Previous Year Revenue],
    [Previous Year Revenue]
)
```

This is DAX.

In TMDL, you define the measure object that stores this expression.

That distinction is critical when automating semantic model development.

### **2.4 Advanced TMDL topics to master**

I would prioritize these:

1. Measure metadata and display folders.
2. Calculation groups and calculation items.
3. Perspectives.
4. Object-level security and row-level security.
5. Partition definitions.
6. Incremental refresh policies.
7. Shared expressions.
8. Model annotations.
9. Format strings and dynamic format strings.
10. Model compatibility and metadata validation.

For deeper study: [Fabric semantic model definition API](https://learn.microsoft.com/en-us/rest/api/fabric/articles/item-management/definitions/semantic-model-definition?utm_source=chatgpt.com).

# **Module 3 — PBIR engineering**

PBIR is where report development becomes interesting.

## **3.1 How PBIR organizes visuals**

Suppose you have an Executive Sales report containing:

- A revenue card.
- A monthly revenue chart.
- A regional sales map.
- A product performance matrix.

In PBIR, visuals are separate objects with their own JSON definitions.

This is important because you can make changes to individual visuals without manipulating an entire report definition.

For example, a visual definition may contain information about:

- Visual type.
- Position and dimensions.
- Data bindings.
- Filters.
- Formatting.
- Query configuration.

## **3.2 Programmatic report modification**

Imagine you have 50 reports, and every report needs the same visual background configuration.

You could write a Python script that:

1. Traverses the report folders.
2. Reads the visual JSON files.
3. Identifies the relevant visual types.
4. Modifies supported formatting properties.
5. Writes the updated definitions.
6. Validates the JSON against the appropriate schemas.
7. Opens the project in Power BI Desktop for validation.

Example of the basic file-processing pattern:

```
import jsonfrom pathlib import Pathreport_path = Path("Sales.Report/definition")for visual_file in report_path.rglob("visual.json"):    with open(visual_file, "r", encoding="utf-8") as f:        visual = json.load(f)    print(f"Processing: {visual_file}")    # Inspect the visual definition.    print(visual.keys())
```

This only reads and inspects visuals. It deliberately doesn't modify unknown properties.

**Advanced principle:** Don't hardcode assumptions about PBIR JSON structures. Use the official schemas, inspect the actual visual definition, and test against the Power BI version you're targeting.

Microsoft's documentation: [PBIR format and schemas](https://learn.microsoft.com/en-us/power-bi/developer/embedded/projects-enhanced-report-format?utm_source=chatgpt.com).

## **3.3 PBIR engineering use cases**

Here are some interesting enterprise use cases:

| Use case             | Implementation                     |
| -------------------- | ---------------------------------- |
| Standardized themes  | Reuse theme resources              |
| Common report pages  | Reuse page definitions             |
| Standardized visuals | Copy compatible visual definitions |
| Batch formatting     | Programmatic JSON transformations  |
| Report auditing      | Inspect JSON metadata              |
| Report comparison    | Git diffs                          |
| Naming conventions   | Automated metadata checks          |

One particularly useful concept is report linting.

You can create a Python script that checks whether:

- Every report has an approved naming convention.
- Every page has a valid identifier.
- Visuals follow naming standards.
- Required report pages exist.
- Approved themes are used.

This is similar to static code analysis in conventional software development.

# **Module 4 — Git and branching strategy**

For enterprise PBIP development, I recommend understanding Git beyond the basic `add`, `commit`, and `push` commands.

## **4.1 Recommended branching model**

For a team of BI developers, a practical model is:

```
main
 │
 ├── feature/new-sales-measures
 │
 ├── feature/executive-report
 │
 ├── bugfix/revenue-calculation
 │
 └── feature/customer-segmentation
```

Each developer works on an isolated branch.

Changes are submitted through pull requests.

After review and validation, changes are merged into the main branch.

## **4.2 What happens when two developers edit the same file?**

This is a critical PBIP engineering challenge.

Consider:

Developer A changes:

```
Total Revenue =
SUM(FactSales[Revenue])
```

Developer B changes:

```
Total Revenue =
CALCULATE(
    SUM(FactSales[Revenue]),
    FactSales[Status] = "Completed"
)
```

Both changes affect the same measure.

Git cannot determine which business definition is correct.

This is a semantic conflict, not merely a technical conflict.

The team needs to agree on the business definition before resolving the merge.

My recommendation:

- Keep business logic centralized in the semantic model.
- Avoid multiple developers editing the same model objects simultaneously.
- Require code review for important measures.
- Establish ownership for shared semantic models.
- Run validation after merges.

## **4.3 What should you commit?**

A good starting `.gitignore` strategy is:

```
# Local Power BI state
**/.pbi/localSettings.json
**/.pbi/cache.abf

# Temporary files
*.tmp
*.log

# OS files
.DS_Store
Thumbs.db
```

This is an illustrative starting point, not a replacement for the `.gitignore` generated by Power BI Desktop. Preserve important project definitions and review any additional exclusions with your team.

Also, avoid committing credentials, connection secrets, or user-specific configuration.

# **Module 5 — Automation with Python, TOM and Power BI tooling**

This is where you can start building genuinely impressive enterprise solutions.

You should understand four things:

| Technology                | Responsibility                           |
| ------------------------- | ---------------------------------------- |
| Python                    | Orchestration and automation             |
| TMDL                      | Model metadata definitions               |
| TOM                       | Programmatic semantic model manipulation |
| Power BI REST/Fabric APIs | Service-level management and deployment  |

Consider an example.

Your company has 30 semantic models.

Every model needs a consistent set of metadata:

- Measure descriptions.
- Display folders.
- Format strings.
- Naming conventions.
- Ownership information.

Instead of manually editing each model, you can build a metadata automation framework.

A potential architecture:

**Metadata configuration**

YAML / JSON / Excel specifications

**Python automation engine**

Read, validate and transform metadata

**TMDL**

Source definitions

**TOM**

Live model operations

**Validation and deployment**

A useful distinction:

- TMDL is excellent for source-controlled model definitions.
- TOM is useful when interacting with a live Analysis Services-compatible model.
- The Fabric APIs are useful for managing service resources and deployment.

You should also learn Tabular Editor, particularly its scripting and model management capabilities.

# **Module 6 — Testing and quality assurance**

An enterprise PBIP project should not be considered ready simply because Power BI Desktop opens it.

You need automated quality checks.

I would implement at least these five categories:

| Test category       | What it checks                          |
| ------------------- | --------------------------------------- |
| File validation     | JSON and TMDL definitions               |
| Model validation    | Relationships, tables and measures      |
| DAX validation      | Calculation correctness                 |
| Report validation   | Pages, visuals and required properties  |
| Business validation | Actual numbers against expected results |

For example, imagine your business requires:

```
Total Revenue = 1,000,000
Total Cost = 700,000
Gross Margin = 300,000
```

Your automated tests should confirm that the model returns the expected results for a known test dataset.

You can use:

- DAX queries.
- TOM-based inspection.
- Tabular Editor.
- Python-based validation.
- Schema validation.
- Fabric APIs.

This is particularly important when multiple developers modify shared business calculations.

# **Module 7 — CI/CD and deployment**

Now we bring everything together.

An enterprise deployment workflow might look like this:

## **PBIP CI/CD architecture**

1. **Developer commits PBIP**

   Changes are pushed to Git.
2. **Pull request**

   Peer review and approval.
3. **Automated validation**

   Validate definitions, model metadata and business logic.
4. **Deploy to Test**

   Publish the semantic model and report to the test environment.
5. **Business acceptance testing**

   Confirm measures, security and report functionality.
6. **Deploy to Production**

   Release the approved version.

One important distinction: Git integration, deployment pipelines, and REST API deployment are related but different mechanisms.

You need to understand how each works, especially dependencies, parameterization, credentials, refresh configuration, and environment-specific connections.

Official starting point: [Power BI content lifecycle management](https://learn.microsoft.com/en-us/power-bi/guidance/powerbi-implementation-planning-content-lifecycle-management-develop-manage?trk=article-ssr-frontend-pulse_little-text-block\&utm_source=chatgpt.com).

# **Module 8 — Advanced resources you should bookmark**

These are the references I would use throughout your learning journey.

[image](https://www.google.com/s2/favicons?domain=https://learn.microsoft.com\&sz=32)

**Microsoft Learn**

- [PBIP architecture and overview](https://learn.microsoft.com/en-us/power-bi/developer/projects/projects-overview?utm_source=chatgpt.com)
- [Semantic model project structure](https://learn.microsoft.com/en-us/power-bi/developer/projects/projects-dataset?utm_source=chatgpt.com)
- [PBIR report structure](https://learn.microsoft.com/en-us/power-bi/developer/projects/projects-report?tabs=desktop\&utm_source=chatgpt.com)
- [TMDL view](https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-tmdl-view?utm_source=chatgpt.com)
- [Semantic model REST API definitions](https://learn.microsoft.com/en-us/rest/api/fabric/articles/item-management/definitions/semantic-model-definition?utm_source=chatgpt.com)

  [image](https://www.google.com/s2/favicons?domain=https://github.com\&sz=32)

  **Microsoft GitHub**
- [Power BI developer samples](https://github.com/microsoft/PowerBI-Developer-Samples?utm_source=chatgpt.com)
- [Microsoft JSON schemas](https://github.com/microsoft/json-schemas?utm_source=chatgpt.com)
- [Tabular Editor](https://github.com/microsoft/TabularEditor?utm_source=chatgpt.com)

# **Your first advanced assignment**

I want you to actually work with the project files rather than just read about them.



Assignment 1

**Build an enterprise-ready PBIP repository**



Create a project with the following architecture:

```
EnterpriseBI/
│
├── reports/
│   ├── Executive.Report/
│   └── Regional.Report/
│
├── models/
│   └── Sales.SemanticModel/
│
├── scripts/
│   ├── validate_model.py
│   └── validate_report.py
│
├── tests/
│   ├── test_measures.py
│   └── test_report_structure.py
│
├── docs/
│   └── architecture.md
│
├── .gitignore
└── README.md
```

This is a proposed repository layout. The Power BI Desktop project folders and their internal references must remain valid when you arrange them this way.

Your deliverables:

1. Two reports sharing one semantic model.
2. A TMDL-based semantic model.
3. PBIR-based report definitions.
4. Git version control.
5. Python scripts for metadata validation.
6. Documentation describing your architecture.

**Success criterion:** Another developer should be able to clone your repository, open the project, understand the model, and make a controlled change without needing your help.

## **One architectural decision before we start coding**

I want to establish your development environment because it affects the examples, scripts, and deployment approach I'll teach you.

**1. Where do you primarily develop Power BI?**

Power BI Desktop

Microsoft Fabric

Both Desktop and Fabric

**2. Which Git platform do you use?**

Azure DevOps

GitHub

Other / Not decided

**3. Which automation language do you prefer?**

Python

PowerShell

Both

**4. What is your ultimate objective?**

Become an advanced PBIP developer

Design enterprise BI architecture

Master PBIP CI/CD and deployment automation

Master all three

Configure my advanced PBIP course&#x20;

My goal is to get you to the point where you can design a PBIP development framework for an entire BI team, not just maintain individual Power BI reports.
