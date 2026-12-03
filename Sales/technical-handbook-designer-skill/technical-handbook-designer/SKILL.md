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
- running headers, f