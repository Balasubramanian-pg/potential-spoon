# Design reference: editorial technical handbook

This reference describes the intended design direction. It is a set of principles, not a rigid theme or a pixel-perfect reproduction of another publication.

## Desired character

- Professional technical publication rather than a slide deck exported to PDF.
- Editorial and information-dense, but not cramped.
- Clear hierarchy with strong chapter identity.
- Diagrams integrated into explanations rather than appended as decoration.
- Varied page compositions within a consistent system.
- Navigation that helps readers understand both location and structure.

## Layout principles

- Establish a repeatable page grid and consistent outer margins.
- Use a two-column layout for concept explanations when it improves scanning.
- Give complex diagrams enough width and height to remain legible.
- Use full-width layouts for architecture, process, and comparison content when needed.
- Use sidebars for prerequisites, cautions, definitions, and operational notes.
- Keep chapter openers visually distinct from instructional pages.
- Avoid large empty decorative regions on pages intended for technical learning.
- Avoid compressing every page to the same density.

## Typography

Define explicit roles for:
- publication title;
- part and chapter title;
- section heading;
- body text;
- lead paragraph;
- figure title and caption;
- table header and cell;
- code;
- metadata and running navigation.

Use readable body sizing and line length. Use a monospaced face for code. Avoid using bold as the only way to create hierarchy.

## Colour semantics

Choose a restrained palette and assign stable meanings. For example:
- primary ink: headings and core text;
- secondary ink: supporting text and metadata;
- accent: navigation and key emphasis;
- process colours: stable categories in diagrams;
- warning: risk or destructive operation;
- success: verified outcome;
- neutral surfaces: code, tables, notes, and figure backgrounds.

Do not rely on colour alone to communicate meaning. Pair colour with labels, shape, line style, or iconography.

## Persistent navigation

Where suitable, include:
- publication title or short name;
- part / chapter identifier;
- section context;
- page number;
- clickable contents and cross-references in digital output.

Keep running elements quiet. They should orient the reader without competing with the content.

## Page archetypes

Build reusable archetypes for cover, contents, part opener, chapter divider, overview, concept, process, architecture, code reference, comparison, worked example, troubleshooting, checklist, glossary, and references.

A consistent design system does not mean every page should look identical.

## Anti-patterns

- Repeating the same three-card layout on every page.
- Oversized headings that waste space without improving hierarchy.
- Decorative diagrams that restate a heading but explain nothing.
- Random accent colours.
- Unlabelled arrows and ambiguous connectors.
- Tiny text inside complex diagrams.
- Tables used where a process diagram would explain the relationship better.
- Screenshots used where editable diagrams or code examples would be clearer.
- Unnecessary gradients, shadows, glass effects, and rounded-card overload.
- A white panel behind every diagram when it breaks the page's visual continuity.
- Full-page chapter dividers that add no useful orientation.
- PDF pages that look acceptable only at browser zoom, not at actual print size.
