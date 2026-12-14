# **Complete guide to PBIP (Power BI Project)**

I'm assuming you mean **PBIP — Power BI Project**, the project-based development format used in Microsoft Power BI.

I'll teach it from the ground up, starting with what it is, why it exists, how its files work, and eventually how to use it in real-world enterprise BI development.

We'll approach this as a practical course rather than just a list of definitions.

## **1. What exactly is PBIP?**

Let's start with the problem PBIP solves.

Imagine you're building a Power BI dashboard for a company. Your report contains:

- 15 report pages.
- 40 charts and tables.
- 25 DAX measures.
- 10 data tables.
- Relationships between tables.
- Power Query transformations.
- Row-level security rules.

You save everything as a `.pbix` file.

The problem? A PBIX is essentially a packaged file. It's not convenient to inspect individual report definitions, track changes in Git, or collaborate on individual components.

Now imagine you and four other developers are working on that same dashboard.

- Developer A changes a DAX measure.
- Developer B changes a report page.
- Developer C changes the data model.
- Developer D changes a visual.
- Developer E reviews the changes.

How do you manage all these changes without constantly exchanging entire PBIX files?

**This is where PBIP comes in.**

PBIP saves the Power BI report and semantic model as separate folders containing readable definition files.

Instead of treating your dashboard as one packaged file, you treat it as a software development project.

**PBIX vs PBIP**

PBIX

# **1 file**

**Sales.pbix**

Report + model packaged together

PBIP

# **Project folder**

**Sales**

Sales.pbip

Sales.Report

Sales.SemanticModel

Conceptual illustration of the project structure.

Microsoft's documentation: [Power BI Projects overview](https://learn.microsoft.com/en-us/power-bi/developer/projects/projects-overview?utm_source=chatgpt.com).

## **2. Why should you learn PBIP?**

Here are the biggest advantages.

| Capability      | Why it matters                                  |
| --------------- | ----------------------------------------------- |
| Git integration | Track changes over time                         |
| Version control | Restore previous versions                       |
| Collaboration   | Multiple developers can work on components      |
| Code editing    | Modify metadata outside Power BI                |
| Reusability     | Reuse report pages and model objects            |
| Automation      | Generate or modify definitions programmatically |
| CI/CD           | Automate deployment between environments        |

Think about PBIP as the difference between manually managing a document and developing a software application.

PBIP brings software engineering practices into Power BI development.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://learn.microsoft.com\&sz=32)

Microsoft Learn+1



## **3. Understanding the PBIP folder structure**

This is probably the most important concept to understand.

A typical PBIP project looks like this:

```
Sales/
│
├── Sales.pbip
│
├── Sales.Report/
│   ├── definition.pbir
│   └── definition/
│       ├── pages/
│       ├── bookmarks/
│       └── ...
│
├── Sales.SemanticModel/
│   ├── definition.pbism
│   ├── definition/
│   │   ├── model.tmdl
│   │   ├── relationships.tmdl
│   │   ├── tables/
│   │   └── expressions.tmdl
│   └── .pbi/
│
└── .gitignore
```

There are three major components.

### **A.&#x20;**`.pbip`**&#x20;file**

This is the entry point of your project.

For example:

`Sales.pbip`

It points to the report folder that Power BI Desktop should open.

It isn't the actual dashboard or the entire semantic model.

### **B.&#x20;**`.Report`**&#x20;folder**

This contains your report definition.

Think about everything you see on the Power BI canvas:

- Report pages.
- Visuals.
- Charts.
- Tables.
- Slicers.
- Filters.
- Bookmarks.
- Visual formatting.

PBIR (Power BI Enhanced Report format) stores report definitions in structured JSON files.

This is useful because you can inspect and modify individual report components.

### **C.&#x20;**`.SemanticModel`**&#x20;folder**

This contains the actual data model.

It includes:

- Tables.
- Columns.
- Measures.
- Relationships.
- Hierarchies.
- Calculation groups.
- Perspectives.
- Roles and security definitions.
- Power Query expressions.

The semantic model is generally stored using TMDL (Tabular Model Definition Language).

[image](https://www.google.com/s2/favicons?domain=https://learn.microsoft.com\&sz=32)

Microsoft Learn+2

## **4. The three technologies you must understand**

PBIP itself is just the project format. To become good at PBIP development, you need to understand three related technologies.

1

**PBIP**

The overall project structure and file organization.

2

**TMDL**

Defines your semantic model: tables, columns, measures, relationships and more.

3

**PBIR**

Defines your report: pages, visuals, layouts, filters and formatting.

A useful analogy:

- PBIP = the project folder.
- TMDL = the data model's source code.
- PBIR = the report's source code.

Let's explore TMDL and PBIR in more detail next.

## **5. TMDL — the language behind your semantic model**

TMDL stands for **Tabular Model Definition Language**.

It is a human-readable language used to define Power BI semantic models.

If you've worked with SQL, Python or YAML, you'll find the concept familiar.

Let's say you have a sales table.

| Product | Revenue | Quantity |
| ------- | ------- | -------- |
| Laptop  | 100,000 | 5        |
| Mobile  | 50,000  | 10       |
| Tablet  | 30,000  | 3        |

You want to create a semantic model with:

- A Sales table.
- A Revenue column.
- A Quantity column.
- A measure called Total Revenue.

In Power BI Desktop, you might create the measure using DAX:

```
Total Revenue =
SUM(Sales[Revenue])
```

When you save the project using TMDL, the model definition is represented in text files.

A simplified example:

```
table Sales

    measure 'Total Revenue' =
        SUM(Sales[Revenue])
        formatString: "#,##0"

    column Product
        dataType: string

    column Revenue
        dataType: double

    column Quantity
        dataType: int64
```

This is illustrative TMDL syntax.

Notice something important: you're defining the model using text rather than relying exclusively on the Power BI interface.

### **What can TMDL represent?**

| Object            | Purpose                              |
| ----------------- | ------------------------------------ |
| Table             | Organizes data                       |
| Column            | Stores model attributes              |
| Measure           | Defines business calculations        |
| Relationship      | Connects tables                      |
| Hierarchy         | Organizes drill-down levels          |
| Calculation group | Organizes reusable calculation logic |
| Role              | Defines security access              |
| Expression        | Stores Power Query expressions       |

### **Why is TMDL powerful?**

Imagine you have 100 measures.

You want to change their display folders or formatting.

Doing everything manually in Power BI could be tedious.

With TMDL, you can inspect and programmatically modify model definitions.

You can also compare changes using Git.

Official documentation: [Power BI semantic model project structure](https://learn.microsoft.com/en-us/power-bi/developer/projects/projects-dataset?utm_source=chatgpt.com).

## **6. PBIR — the language behind your reports**

PBIR stands for **Power BI Enhanced Report format**.

Remember the `.Report` folder?

PBIR defines what happens inside that folder.

Suppose you create a report with three pages:

1. Executive Summary
2. Sales Performance
3. Regional Analysis

Each page has its own definition, and its visuals have individual definitions.

A simplified representation might look like this:

```
Sales.Report/
│
├── definition.pbir
│
└── definition/
    │
    ├── report.json
    │
    ├── pages/
    │   ├── page1/
    │   │   ├── page.json
    │   │   └── visuals/
    │   │
    │   ├── page2/
    │   │   ├── page.json
    │   │   └── visuals/
    │   │
    │   └── page3/
    │       ├── page.json
    │       └── visuals/
    │
    └── bookmarks/
```

The exact files depend on the report and PBIR version.

### **What can you do with PBIR?**

Imagine your company has 20 Power BI reports.

Every report needs:

- The same company logo.
- The same colour scheme.
- The same page dimensions.
- Standardized titles.
- Standardized navigation.

Instead of manually rebuilding everything, you can reuse report components and automate supported metadata changes.

For example, developers can programmatically update visual properties across multiple reports.

This is one of the biggest productivity benefits of PBIR.

Microsoft documentation: [Enhanced report format](https://learn.microsoft.com/en-us/power-bi/developer/embedded/projects-enhanced-report-format?utm_source=chatgpt.com).

## **7. How to create your first PBIP project**

Let's get practical.

Hands-on exercise

You need:

- Power BI Desktop.
- Visual Studio Code.
- Git.
- A sample dataset.

### **Step 1: Create a Power BI report**

Open Power BI Desktop.

Load an Excel or CSV dataset.

Create a simple report containing:

- Total Revenue card.
- Revenue by Month chart.
- Revenue by Region chart.
- Product performance table.

### **Step 2: Save as PBIP**

In Power BI Desktop:

1. Open File.
2. Select Save As.
3. Choose Power BI Project (`.pbip`).
4. Select your project folder.
5. Save.

Your project will look something like:

```
MyFirstProject/
│
├── MyFirstProject.pbip
├── MyFirstProject.Report/
├── MyFirstProject.SemanticModel/
└── .gitignore
```

### **Step 3: Open the project in VS Code**

Open VS Code.

Select:

`File → Open Folder`

Choose your PBIP project folder.

You can now explore the report and semantic model definitions.

### **Step 4: Inspect the semantic model**

Navigate to:

`MyFirstProject.SemanticModel/definition/`

Explore the TMDL files.

Find your Sales table.

Look for the Total Revenue measure.

Understand how the model is represented in text.

### **Step 5: Inspect the report**

Navigate to:

`MyFirstProject.Report/definition/`

Explore the pages and visual definitions.

Try identifying the visual that represents your Revenue by Month chart.

### **Step 6: Make a controlled change**

Start with something small in a supported TMDL or PBIR property.

Save your changes and reopen or refresh the project as appropriate.

Power BI Desktop can detect external changes and offer to apply them. Always save your work first and validate the project after editing.

**Important:** Don't randomly edit JSON or TMDL files. Invalid metadata can prevent a project from loading.

## **8. PBIP and Git — where things get interesting**

This is where PBIP becomes especially valuable in enterprise environments.

First, understand Git.

Git is a version control system.

It tracks changes to your project over time.

Imagine the following situation:

**A typical team development workflow**

**Main branch**

Approved production-ready report

**Developer A**

Creates a new DAX measure

Feature branch

**Developer B**

Changes report visuals

Feature branch

**Pull requests and code review**

Review changes and resolve conflicts

**Merge into main**

Validated changes become part of the shared project

### **Some Git commands you should know**

```
# Initialize Git
git init

# Check changed files
git status

# Add project files
git add .

# Commit changes
git commit -m "Initial Power BI project"

# Create a development branch
git checkout -b feature/revenue-measures

# Push changes
git push origin feature/revenue-measures
```

### **Why not simply use PBIX with Git?**

PBIX is a packaged binary-style format, so it isn't suitable for meaningful line-by-line code reviews.

PBIP exposes individual definitions as text files.

You can therefore see:

- Which measure changed.
- Which visual changed.
- Which page was added.
- Which model relationship changed.

This makes Git much more useful.

One important detail: don't commit local cache files such as `cache.abf` or per-user settings. Power BI's generated `.gitignore` excludes these by default.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://learn.microsoft.com\&sz=32)

Microsoft Learn+2



## **9. PBIP in enterprise development**

Let's take this one step further.

Imagine a company has three Power BI environments:

| Environment | Purpose                         |
| ----------- | ------------------------------- |
| Development | Developers build and test       |
| Testing     | Business users validate         |
| Production  | Final reports consumed by users |

A typical development lifecycle looks like this:

**Development**

PBIP + VS Code + Power BI Desktop

**Git repository**

Version control and code review

**CI/CD pipeline**

Validation, deployment and automation

**Testing**

Validation

**Production**

Release

### **What is CI/CD?**

CI means Continuous Integration.

CD means Continuous Delivery or Continuous Deployment, depending on the workflow.

In Power BI development, this can mean:

- Automatically checking model definitions.
- Validating report metadata.
- Checking DAX expressions.
- Deploying models and reports.
- Applying environment-specific configurations.
- Maintaining development, test and production versions.

PBIP provides the source files that make these workflows possible. It doesn't automatically implement the pipeline.

You can use Azure DevOps or GitHub Actions, along with Microsoft Fabric deployment capabilities and APIs.

[image](https://www.google.com/s2/favicons?domain=https://learn.microsoft.com\&sz=32)

Microsoft Learn+1

## **10. Important differences you must not confuse**

There are several terms that sound similar but mean different things.

| Term | Meaning                                                   |
| ---- | --------------------------------------------------------- |
| PBIX | Packaged Power BI Desktop file                            |
| PBIP | Power BI project format                                   |
| PBIR | Enhanced report definition format                         |
| TMDL | Semantic model definition language                        |
| TMSL | Tabular Model Scripting Language                          |
| DAX  | Language for calculations and queries                     |
| M    | Power Query transformation language                       |
| TOM  | Object model for programmatically managing tabular models |

A particularly important distinction:

**DAX is not TMDL.**

DAX defines calculations. TMDL defines the semantic model that contains those calculations.

Similarly:

**PBIR is not DAX.**

PBIR describes the report's pages, visuals and configurations, not the business calculations themselves.

## **11. Limitations of PBIP**

PBIP is powerful, but it isn't magic.

Some things you should be aware of:

1. PBIP projects contain multiple files and folders, so file management is more involved than PBIX.
2. Not every project property is supported for external editing.
3. Incorrect manual changes can prevent Power BI Desktop from opening a project.
4. Git merge conflicts can still occur.
5. Local data cache and user-specific settings should generally not be shared.
6. Some Power BI features have limitations in PBIP workflows. For example, Microsoft documents sensitivity-label limitations.
7. PBIP doesn't automatically deploy reports to production. You still need an appropriate publishing or deployment workflow.

Also, PBIP can be converted to PBIX and vice versa using Power BI Desktop's Save As functionality.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://learn.microsoft.com\&sz=32)

Microsoft Learn+1



# **12. Your PBIP learning roadmap**

I would recommend learning PBIP in the following order.

## **PBIP developer learning path**

1. **Power BI fundamentals**

   Foundation
   - Power BI Desktop
   - Power Query
   - Data modelling
   - DAX
   - Relationships
2. **PBIP fundamentals**
   - PBIX vs PBIP
   - Project structure
   - Report folder
   - Semantic model folder
   - Configuration files
3. **TMDL development**
   - Tables and columns
   - Measures
   - Relationships
   - Calculation groups
   - Perspectives and roles
4. **PBIR development**
   - Page definitions
   - Visual definitions
   - Bookmarks
   - Filters
   - JSON schemas
5. **Developer tools**
   - VS Code
   - Tabular Editor
   - TOM
   - Power BI external tools
   - Power BI APIs
6. **Version control**
   - Git fundamentals
   - Branching
   - Pull requests
   - Merge conflicts
   - Code reviews
7. **Enterprise development**
   - CI/CD
   - Deployment pipelines
   - Environment configuration
   - Automated testing
   - Governance and security

## **13. Let's test your understanding**

Before moving into advanced PBIP development, let's see how well you've understood the fundamentals.

**PBIP fundamentals quiz**

0/5 answered

**1. What is PBIP primarily used for?**

Creating DAX calculations

Saving Power BI projects in a development-friendly folder structure

Connecting Power BI to SQL

Creating Excel workbooks

**2. Which technology defines the semantic model?**

PBIR

DAX

TMDL

Git

**3. What does PBIR represent?**

Report definitions

Database connections

DAX measures

Git commits

**4. Why is PBIP useful with Git?**

It compresses files

It converts DAX into SQL

It makes definitions readable and trackable as text

It automatically publishes reports

**5. What is the role of DAX?**

Define report page layout

Write calculations and analytical expressions

Manage Git branches

Define the PBIP folder

Submit answers

## **14. What I suggest we build together**

Rather than learning PBIP theoretically, let's build an actual enterprise-style Power BI project.

We'll create a project called `Enterprise Sales Analytics`.

It will include:

- A properly structured PBIP folder.
- A reusable semantic model.
- Fact and dimension tables.
- DAX measures.
- TMDL definitions.
- PBIR report pages.
- Git version control.
- Automated deployment workflow.

By the end, you'll understand not just how to create a Power BI dashboard, but how to develop and maintain Power BI projects like a software engineering team.

**One question before we begin:**

What is your current Power BI experience?

- Beginner — I know Excel, but I'm new to Power BI.
- Intermediate — I can create dashboards and write basic DAX.
- Advanced — I know DAX, modelling and Power Query; I want to master PBIP and enterprise development.

Your answer will help me set the right teaching level.
