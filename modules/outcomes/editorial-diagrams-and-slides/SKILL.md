---
name: design-editorial-diagrams-and-slides
description: "Author editorial HTML/SVG diagrams (54 visual types at 4/10 density), code-backed interactive architecture/PR explainers, and fixed 1920x1080 zero-dependency HTML slide decks. Not for responsive marketing websites or dashboards."
---

# Editorial Diagrams, Explainers & HTML Slide Decks

## When to invoke
Use when designing publication-grade architecture/process/data diagrams (`HTML + inline SVG`), interactive code-backed codebase or PR explainers, or zero-dependency HTML presentation decks (including `.pptx` conversions).

## When NOT to invoke
Do NOT invoke for responsive websites, marketing landing pages, or app UIs (where `320px` mobile reflow rules apply instead of fixed-stage scaling or schematic grids).

---

## Track A: Editorial Diagrams & Code-Backed Explainers

### 1. First Principle: Deletion Is Craft
Before drawing, ask: *"Will a reader understand this faster from a diagram than from a clean paragraph or table?"* If no, do not draw.
- **Target density: `4/10`.** Every node represents one distinct idea; merge nodes that always travel together. Above `9` nodes, split into two focused diagrams or an interactive stepped view.
- **Every edge earns its ink:** if proximity or alignment already communicates sequence/grouping, delete the arrow.
- **Editorial focal color:** reserve the primary accent (e.g., coral/brand accent) for **`1–2` focal nodes** per diagram. Painting 6 nodes accent erases hierarchy.
- **Style lock first:** match the active project's brand palette/typography (never ship generic default colors into a branded repo).

### 2. Choose Semantic Pattern -> Visual Type (54-Type Taxonomy)
Select layout by the exact structural relationship:
- **Systems & Code:** Architecture, Architecture Delta (synchronized Before/After + Changes ledger), Layer Stack, Sequence, State Machine (Lifecycle Phase Map), ER/Data Model, Data Flow, Deployment, Dependency Arc Graph, Packet Structure, Git Graph.
- **Process & Org:** Flowchart (incl. paired policy-evaluation traces), Swimlane, Service Blueprint, User Journey, Steps, Timeline, Loop/Flywheel, Tree / Block Decomposition, Org Chart.
- **Spatial & Physical:** Exploded Axonometric (assembly teardown along one axis), Axonometric Plan (floor/site rooms).
- **Analytical & Comparative:** Quadrant, Wardley Map, Venn, Pyramid/Funnel, Sankey, Waterfall (signed bridge), Bar/Dumbbell, Slopegraph/Bump/Ridgeline, Treemap/Marimekko, Heatmap, Radar/Polar, Beeswarm/Box Plot, Gantt.

### 3. Code-Backed Accuracy & Verification
- For codebase/PR architecture explainers, derive every box, route, table, and edge from **actual read source files** (cite file paths/symbols)—never invent fictional middleware or services.
- **Static by default:** add reveal animation only when ordered sequence genuinely clarifies causality; honor `prefers-reduced-motion`.
- **Visual SVG QA:** render in headless Chromium and inspect at `100%` scale to confirm zero clipped text, zero overlapping labels/arrows, crisp `non-scaling-stroke` lines, and `>= 4.5:1` label contrast.

---

## Track B: Zero-Dependency HTML Slide Decks (`1920x1080` Fixed Stage)

### 1. Non-Negotiable Fixed 16:9 Stage Invariants
Slide decks are **exempt** from website `320px` reflow rules—every slide is authored inside a fixed `1920x1080` stage scaled uniformly via CSS transform to fit any viewport (letterboxed/pillarboxed cleanly, never reflowed):
- Control active slides via `visibility`, `opacity`, and `pointer-events` (never `display: none` / `display: block`, which clashes with `.slide-content { display: flex }` overrides).
- Zero npm/bundler dependencies: one self-contained `.html` file (inline CSS/JS + keyboard arrows, space, swipe, progress bar, slide counter, and `prefers-reduced-motion`).
- Use `calc(-1 * clamp(...))` if negating CSS functions outside the stage.

### 2. Density Calibration & Show-Don't-Tell Style Discovery
Lock density mode upfront:
- **Speaker-led (keynote/pitch):** 1 big idea per slide, oversized display type, generous negative space, `1–3` short lines max, visual/diagram carries the weight.
- **Reading-first (report/async memo):** structured 2-column grids, crisp tables/charts, `4–6` scannable points max—split onto a continuation slide the moment content crowds the `1920x1080` safe margin.
- **Style discovery:** on ambiguous briefs, generate `3` distinct live visual preview cards (never abstract mood words, never default `Inter`/purple/Space-Grotesk clones) before building the full deck.

### 3. Deck Verification Gate
Render and visually inspect representative slides at `1280x720` AND a phone viewport (`390x844`): verify strict `16:9` aspect preservation, zero text clipping/overflow, zero overlapping panels, smooth keyboard navigation, and zero broken images.
