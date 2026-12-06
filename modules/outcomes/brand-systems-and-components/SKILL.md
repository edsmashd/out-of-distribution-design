---
name: design-brand-systems-and-components
description: "Architect DESIGN.md token systems, select from 5 visual languages, leverage curated non-generic UI libraries, build live HTML product demos/device frames/SVG spot art, and apply Tailwind v4, shadcn/ui, React/Next.js, or Google Stitch conventions. Not for single-screen unslop."
---

# Brand Systems, Visual Languages & Component Craft

## When to invoke
Use when creating or extracting a `DESIGN.md` / DTCG token system, choosing a distinctive visual language for greenfield brand work, sourcing non-generic UI patterns/components, crafting live HTML product demos/device frames/SVG spot illustrations, or implementing inside Tailwind v4, shadcn/ui, React/Next.js, or Google Stitch.

## When NOT to invoke
Do NOT invoke for targeted unslop/polish sweeps on an existing screen (`unslop-and-polish`), scroll films (`scroll-and-motion-worlds`), or diagrams/decks (`editorial-diagrams-and-slides`).

## 1. Three-Layer Token Architecture (`DESIGN.md` + `:root` / `@theme`)
Structure every design system in three strict tiers so themes re-skin cleanly without component edits:
1. **Primitives:** raw OKLCH neutral ramp (`50–950`), accent scale, spacing (`4px` base), radius scale, type families, custom easing curves.
2. **Semantic roles:** `--bg-canvas`, `--bg-surface`, `--bg-elevated`, `--ink-primary`, `--ink-secondary`, `--ink-muted`, `--border-subtle`, `--accent`, `--accent-ink`, `--focus-ring`, plus status roles (`>= 15°` OKLCH away from accent).
3. **Component tokens:** button padding/radius, card elevation, input height (`>= 44px` touch), table row height.
Document the locked system in `DESIGN.md` (and `SITE.md` for multi-page constitutions) so every future session inherits exact truth.

## 2. Five Visual Languages (Commit to One; Never Mush Together)

| Language | Best For | Visual Signature |
|---|---|---|
| **Editorial & Print** | Publishing, hospitality, local places, essays, studios | Warm paper (`#F2EEE6`), high-contrast serif + grotesk pairing, `1px` hairlines, generous margins, real photography |
| **Modern Minimal SaaS** | B2B, APIs, developer tools, productivity apps | Near-neutral graphite/alabaster surfaces, crisp neutral sans + tabular mono, live HTML UI frames, razor-sharp alignment |
| **Atmospheric & Dark** | Creative AI, cinema, audio, gaming, flagship tech launches | Cool ink dark (`#07080B`), luminance steps + `8%` white hairlines (zero drop shadows), 1 rich lit focal visual or subtle shader |
| **Playful & Expressive** | Consumer apps, youth/community, games, bold campaigns | Saturated committed palette or tactile surfaces, expressive display type, springy physical feedback, custom spot illustrations |
| **Swiss & Brutalist** | Architecture, industrial hardware, manifestos, data instruments | Strict exposed grids, `0–4px` sharp corners, high-contrast black/off-white + 1 signal color, oversized tabular figures |

## 3. Escaping the Generic AI Look (Curated Pattern Libraries & Original Visuals)
- **Curated reference & component ecosystems (when seeking non-generic primitives/inspiration):** `mobbin.com` & `refero.design` (real shipped app flows), `21st.dev`, `horizonx.so`, `untitledui.com`, `affectui.com`, `reactbits.dev`, `magicui.design`, `ui.aceternity.com`. Adapt **mechanisms and ergonomics** into the project's own tokens—never paste mismatched component styles together.
- **Live HTML App-Frames (`html-demo`):** for software/SaaS heroes, draw a real interactive slice of the actual product in crisp HTML/CSS (e.g., an interactive code diff, live filterable ledger, or working command bar) inside a restrained frame—far sharper than blurry screenshots or fake generic dashboard cards.
- **Device Frames & Software Photography:** when staging screenshots on devices, align perspective, screen bezel reflection, soft ambient contact shadow, and realistic lighting—never slap a harsh CSS `box-shadow` rectangle onto a rainbow gradient.
- **Hand-Authored SVG Spot Illustrations:** use a unified viewBox (`480x360` or square), consistent stroke weight (`1.5–2px`), `2–3` palette tokens from the active direction (flat editorial, ink-sketch, isometric mono, or riso/halftone grain)—never generic stock corporate blobs.

## 4. Stack Integration Rules (Delta-Only)
- **Tailwind CSS v4:** declare tokens inside `@theme` / `:root` in CSS (`@import "tailwindcss";`); ban arbitrary one-off hex/pixel classes (`bg-[#123456]`, `mt-[13px]`) in favor of semantic utilities.
- **shadcn/ui (Radix / Base UI):** preserve accessible primitive semantics (focus traps, keyboard nav, ARIA attributes, trigger-anchored popovers); customize via CSS variables and clean component variants rather than fighting primitive state selectors.
- **React 19 / Next.js App Router:** keep scroll/pointer animations in thin `'use client'` leaves; never store continuous animation/scroll values in React `useState`; keep server components lean and ensure SSR HTML renders visible content before hydration.
- **Google Stitch MCP (`stitch-skills`):** feed a sharp, specific prompt or locked `DESIGN.md` before generation; inspect generated screens against the craft floor before porting into production React/Vite/Tailwind components.
