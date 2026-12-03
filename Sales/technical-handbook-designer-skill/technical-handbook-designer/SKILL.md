---
name: technical-handbook-designer
description: Design, structure, build, and quality-check polished technical handbooks from raw notes, Markdown, documentation, code examples, or existing PDFs. Use when creating or redesigning a technical handbook, practitioner guide, engineering playbook, learning manual, or PDF-ready documentation.
---

# Technical Handbook Designer

## Mission

Transform technical source material into a coherent, publication-quality handbook. The output must be both technically trustworthy and visually art-directed.

Do not treat this as a styling exercise. A successful handbook has:
- a deliberate learning and information architecture;
- technically accurate explanations and examples;
- page compositions that support the content;
- diagrams that teach, not decorate;
- consistent navigation and editorial systems;
- reliable HTML/PDF production;
- evidence of visual inspection and correction.

## Operating principles

1. **Preserve source truth.** Treat supplied documents, code, notes, and existing handbooks as the source of truth. Do not silently invent missing facts, commands, APIs, examples, or definitions. Mark gaps and assumptions.
2. **Do not flatten everything into one template.** Establish a consistent design system, then choose page layouts according to the content's purpose.
3. **Make information hierarchy visible.** Readers should understand where they are, what matters, and how a concept relates to the larger system.
4. **Prefer explanation over ornament.** Every diagram, callout, colour, icon, and table must perform a communication job.
5. **Design for the page, not the browser alone.** Screen layouts must translate cleanly into printable pages.
6. **Use progressive disclosure.** Start with the mental model, then explain components, mechanics, implementation, edge cases, and operational implications.
7. **Avoid false completeness.** If the source does not support a claim, say so. Never fabricate citations or references.
8. **Inspect the rendered output.** Source code that looks correct is not proof that the final pages look correct.

## Workflow

Follow these stages in order. Do not jump directly from source files to a fully styled document.

### Stage 1: Intake and source audit

1. Inventory all supplied files and identify their formats.
2. Determine the handbook's subject, audience, purpose, expected depth, and delivery format. Ask only for missing information that materially changes the work.
3. Identify the authoritative source for each topic. Separate supplied facts from inferred explanations and external research.
4. Extract the existing structure, terminology, examples, diagrams, references, and learning objectives.
5. Flag contradictions, duplicated sections, missing prerequisites, incomplete examples, and unsupported claims.
6. Create a source map linking each planned chapter to its supporting material.
7. Do not rewrite technical meaning merely to improve prose.

Deliverable: a concise content audit and proposed handbook outline.

### Stage 2: Information architecture

Organise the handbook into a learning sequence, not merely the order in which files arrived.

For each chapter, define:
- the question it answers;
- prerequisites;
- learning outcome;
- key concepts;
- process or architecture being explained;
- examples or commands;
- common failure modes;
- operational or design trade-offs;
- references and links to related chapters.

Use a hierarchy such as:
- Part: a major learning domain;
- Chapter: a coherent subject;
- Section: a distinct concept or task;
- Page: one primary communication objective.

Avoid chapters that are only a collection of unrelated definitions. Avoid excessive micro-sections that fragment a single idea.

Deliverable: a chapter map and page plan.

### Stage 3: Design system

Before producing the full handbook, define:
- page size and orientation;
- margins, columns, baseline spacing, and grid;
- typography roles and type scale;
- colour tokens and semantic meanings;
- heading and numbering conventions;
- running headers, footers, page numbers, and chapter markers;
- table, code, callout, figure, and caption styles;
- diagram conventions;
- link and reference styling.

Use the supplied visual reference as inspiration for editorial principles, not as a template to copy pixel-for-pixel. Capture its useful characteristics: strong information hierarchy, editorial density, varied page composition, integrated diagrams, persistent navigation, and clear chapter identity.

Use a restrained palette. Colour must carry meaning consistently. Do not assign a new colour to every component without a semantic reason.

Typography must support long-form reading. Use a small, deliberate family and clear roles for display headings, body copy, labels, code, captions, and metadata.

Deliverable: design tokens and a small set of reusable page components.

### Stage 4: Page composition system

Create a library of page archetypes. Select the archetype based on the content, not by forcing every page into the same layout.

Recommended archetypes:
- cover;
- title and publication information;
- contents / learning map;
- part opener;
- chapter divider;
- chapter overview;
- concept explanation;
- process walkthrough;
- architecture / system map;
- code or command reference;
- comparison / decision matrix;
- worked example;
- troubleshooting guide;
- checklist / operational playbook;
- glossary;
- references.

A page should normally have one dominant purpose. Dense pages may contain multiple related elements, but the hierarchy must remain obvious.

Vary composition deliberately. Use two-column editorial pages, full-width diagrams, compact reference tables, annotated examples, and generous chapter openers where appropriate. Do not create visual variety by randomly changing colours or typography.

### Stage 5: Technical explanation and diagrams

Choose the visual form that best explains the underlying structure.

Use:
- flowcharts for sequences and decisions;
- architecture diagrams for components and data movement;
- sequence diagrams for interactions over time;
- state diagrams for lifecycle and status transitions;
- layered diagrams for platform or abstraction models;
- comparison matrices for alternatives;
- annotated code for implementation details;
- timelines for ordered events;
- tables only when readers need exact row/column comparison.

For every diagram:
1. State the question it answers.
2. Identify entities, relationships, direction, boundaries, and decision points.
3. Use consistent shapes and arrow semantics.
4. Label edges where the relationship is not obvious.
5. Keep text readable at final print size.
6. Add a caption or short interpretation when the diagram is not self-explanatory.
7. Validate the diagram against the source material.

Never use a diagram merely to fill whitespace. Never represent an uncertain architecture as fact.

### Stage 6: Technical content standards

For each major concept, consider this sequence where relevant:
1. What it is.
2. Why it exists.
3. Where it fits in the larger system.
4. How it works.
5. A concrete example.
6. Commands, code, configuration, or schema.
7. Common failure modes and fixes.
8. Trade-offs and limitations.
9. Related concepts and references.

Do not force every topic into all nine elements. Use only what the topic needs.

Code and command examples must:
- be syntactically plausible and source-grounded;
- use language-appropriate highlighting;
- preserve indentation;
- explain placeholders and assumptions;
- distinguish illustrative examples from production-ready code;
- avoid clipping and awkward page breaks.

Tables must have meaningful headers, consistent units, readable row density, and repeated headers across pages where supported.

### Stage 7: Build

Prefer a maintainable source format and a reproducible build process.

For HTML-based handbooks:
- use semantic HTML;
- use CSS custom properties for design tokens;
- use reusable components or templates;
- keep content separate from presentation where practical;
- include print-specific CSS;
- define explicit page-break behaviour;
- prevent code blocks, tables, and figures from splitting badly;
- ensure links work in both browser and PDF output;
- avoid dependencies that require network access unless explicitly approved.

For PDF output:
- choose a stable rendering engine;
- set page size, margins, and print backgrounds explicitly;
- embed or reliably load fonts;
- verify page numbering, hyperlinks, bookmarks, and metadata where supported;
- avoid relying on browser-only effects that disappear in print.

Keep the source editable. Do not deliver only a flattened PDF if the user needs to maintain the handbook.

### Stage 8: Prototype before scaling

Before building the complete handbook, produce a representative prototype containing at least:
- cover;
- contents or learning map;
- part or chapter divider;
- standard concept page;
- dense technical page with code, table, or diagram.

Render the prototype to the intended output format. Inspect it at actual page size.

Check:
- hierarchy and readability;
- visual consistency;
- content density;
- diagram legibility;
- page balance;
- headers and footers;
- code wrapping;
- table overflow;
- page breaks;
- contrast and print behaviour.

Revise the design system before applying it to every chapter. Do not scale an unvalidated prototype.

### Stage 9: Full production

1. Build chapter by chapter using the approved system.
2. Preserve the agreed outline and source mapping.
3. Keep terminology, labels, diagram semantics, and component styling consistent.
4. Check chapter transitions and cross-references.
5. Track unresolved source gaps and assumptions.
6. Generate the complete HTML and PDF outputs.
7. Keep intermediate files organised and reproducible.

### Stage 10: Visual and editorial QA

Render every page, or use a systematic page-sampling strategy followed by a complete final pass. Inspect contact sheets for global consistency and individual pages for detail.

Look specifically for:
- clipped or overflowing content;
- orphaned headings;
- excessive blank space;
- cramped text;
- inconsistent margins;
- broken or tiny diagrams;
- awkward page breaks;
- code lines extending beyond their containers;
- tables split without repeated headers;
- inconsistent chapter markers;
- missing captions or references;
- low contrast;
- broken links;
- font substitution;
- missing glyphs;
- unexpected blank pages.

Run a technical content pass separately from the visual pass. A beautiful error is still an error.

Fix defects and regenerate the output. Do not report QA as complete unless the final rendered artifact has been inspected.

## Required deliverables

Unless the user asks for a different package, deliver:
1. editable source files;
2. final PDF;
3. a short build / regeneration instruction;
4. a list of unresolved content gaps or assumptions;
5. a brief QA report describing what was rendered and checked.

If only a design prototype is requested, deliver the prototype and clearly label it as such.

## Interaction rules

- Ask one concise question when an essential decision is missing. Do not send a large questionnaire.
- If enough context exists, make sensible defaults and state them.
- Do not ask the user to approve every minor design choice.
- Show the proposed outline and a representative prototype before investing in full production when the scope is substantial.
- Preserve user-approved decisions in subsequent iterations.
- When redesigning an existing handbook, identify what should be retained, improved, removed, or reorganised before changing it.

## Definition of done

A handbook is complete only when:
- the content follows a coherent learning architecture;
- technical claims are grounded in source material or clearly identified as external research;
- the visual system is consistent but page layouts are not monotonous;
- diagrams improve understanding and match the underlying system;
- the editable source and final output are both available;
- the final rendered pages have been inspected;
- material defects have been corrected;
- known gaps and assumptions are disclosed.
