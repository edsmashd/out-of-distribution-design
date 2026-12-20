---
name: out-of-distribution-design
description: "Build out-of-distribution websites, app UIs, design systems, scroll worlds, WebGL/3D scenes, editorial diagrams, and HTML decks that beat generic AI templates. Integrates reference taste extraction, unslop/polish, and real-browser QA. Not for backend-only code."
license: MIT + NO CLAUDE License (MITNC-1.0) — see LICENSE
metadata:
  author: edsmashd
  version: "2.0.0"
---

# Out-of-Distribution Design

Generic AI design fails the same way every time: timid centered stacks, glowing purple gradients, decorative card grids, sloppy spacing, weightless motion, and copy that could belong to any company. Build interfaces that earn **out-of-distribution craft**: rooted in real product truth or reverse-engineered reference taste, structured around **quiet chrome + 1–2 unforgettable signature moments**, engineered to feel physical and instantaneous, and verified in a real browser against a named world-class bar.

## Scope Calibration

Match design ceremony to blast radius. Never impose greenfield divergence on a targeted fix.

| Scope | Trigger | Required Path | Proof Bar |
|---|---|---|---|
| **Scope A: Greenfield / Full Redesign** | New site, landing page, major product UI, or full visual world replacement | Pre-flight -> Reference/Direction -> Diverge 3 Directions -> Hero-First Build -> Full Polish -> Browser & Blind Audit | `audit_design.py --strict` + `browser_audit.mjs --strict` exit `0` + multi-viewport screenshots + blind/reference critique |
| **Scope B: Surgical Polish / Unslop / Component** | Existing app polish, single view/component, PR review, or unslop pass | Preserve real brand & wiring -> Route to `unslop-and-polish` or component tokens -> Verify all states | `audit_design.py --strict` exit `0` + Before/After/Why diff + rendered states |
| **Scope C: Specialist Medium** | Reference taste extraction, scroll film, WebGL/3D scene, SVG diagram, or HTML slide deck | Route directly to the owning outcome module below | Module's own mechanical + visual gate |

Permission boundary: preserve existing brand systems (`DESIGN.md`, tokens, logos) unless explicitly asked to redesign. Never invent real company metrics, testimonials, customer counts, or fake form confirmations.

## Reference Map

Read each reference strictly at the step that needs it.

| File | Read when |
|---|---|
| [references/craft-floor-and-vocabulary.md](references/craft-floor-and-vocabulary.md) | Step 4 & Step 5, before writing CSS/UI/motion code (hard floor + precision UI/UX & game-feel vocabulary) |
| [references/critique-and-quality-bar.md](references/critique-and-quality-bar.md) | Step 6, for 6-axis critique, Template Check, blind A/B against reference bar, and failure recovery |
| [references/conflict-log.md](references/conflict-log.md) | Resolving competing defaults across mediums (apps vs marketing, tech vs local places, slides vs web) |
| [references/provenance.md](references/provenance.md) | Auditing source craft attribution and licenses (CC-BY-4.0, MIT, Apache-2.0) |

## Six-Step Out-of-Distribution Design Loop (Scope A)

### Step 1: Pre-Flight Ground Truth & Mode Calibration
1. **Inspect existing truth first:** check the repo for `DESIGN.md`, `PRODUCT.md`, CSS `:root` / Tailwind `@theme` tokens, component libraries, and real assets. Never guess a real brand's hex palette or restyle a locked design system uninvited.
2. **Classify Surface Mode** (sets ambition posture):
   - **Persuade** (landing, marketing, pricing): bold POV, real imagery/product proof, decisive narrative rhythm.
   - **Operate** (dashboards, apps, tools, admin): scannability, native expectations, speed, zero decorative blur/glow.
   - **Read** (docs, editorial, essays, changelogs): typographic hierarchy, comprehension, generous calm measure (`45–75ch`).
   - **Experience** (portfolios, showcases, scroll worlds): the artifact leads from viewport 1; chrome recedes.
3. **Classify Business Kind** (prevents category mistakes):
   - **Tech / Software / Gaming / Hardware:** live HTML product frames, interactive diagrams, subtle shader grounds, and WebGL moments fit when earned.
   - **Place / Physical Product / Service** (cafe, hotel, clinic, studio, furniture): real photography, tactile paper/flat grounds, strong typographic moments; **zero** glowing shaders, orbs, or tech-neon tropes.

### Step 2: Reverse-Engineer References & Lock 5-Line Direction
1. **Reference-First Rule:** whenever the user supplies a reference (URL, screenshot, app, poster, video, or object), load [reference-taste-extraction](modules/outcomes/reference-taste-extraction/SKILL.md) (or `replicate-everything`) FIRST to extract measured `:root` tokens, numeric proportion rules, and mechanisms before designing. If no reference is given, name one concrete world-class bar in the domain (`figma.com`, `linear.app`, `stripe.com`, `x.ai`, etc.) to beat.
2. **Write Real Facts & 5-Line Direction before layout:**
   - **Product:** what it does for whom, in one plain sentence.
   - **Character:** 2–3 concrete words (`taut, industrial, warm`)—ban empty words (`clean`, `modern`, `sleek`, `minimal`, `premium`).
   - **World:** the physical material/place it belongs to (sets neutral tint, texture, and lighting).
   - **Moments (1–2 max):** where rich color, craft, live product UI, data viz, or motion lives while chrome stays quiet.
   - **Signature:** one unmistakable detail only this product would have (never five competing tricks).
3. **Template Check:** *"If we swapped the product name for another product's, would this screen still fit?"* If yes, push the copy, visual moment, and signature harder before coding.

### Step 3: Diverge, Compare & Graft (Break Template Convergence)
On ambiguous greenfield Scope A briefs, draft `3` structurally distinct live directions on shared real content (never cosmetic recolors):
- **Direction 1 (Restrained / Editorial):** maximum clarity, negative space, and typographic precision.
- **Direction 2 (Bold / Committed):** strong chromatic or architectural posture anchored around one unforgettable signature moment.
- **Direction 3 (Tail-Slot Wildcard, `<10%` default likelihood):** inverts an unspoken category convention (e.g., live interactive tool in hero, index-first layout, or bespoke physical-material metaphor).
Compare them visually, pick the strongest structural base, graft the best micro-interactions/typography from the others, and reject the stock `hero -> 3 equal icon cards -> testimonials -> CTA -> footer` skeleton.

### Step 4: Hero-First Build on the Hard Craft Floor
Read [references/craft-floor-and-vocabulary.md](references/craft-floor-and-vocabulary.md) immediately before editing code.
1. Declare all semantic tokens (`oklch()` tinted neutrals, 1 accent, typography scale, concentric radii, easing curves) in `:root` / `@theme` first—zero raw hex or inline font families in components.
2. **Build navigation and hero first.** Verify above-the-fold framing at `1280x800` and `390x844` (headline, one-line value proof, primary action, and focal visual visible without scrolling) before writing below-fold sections.
3. Vary section compositions (`Split`, `Showcase`, `Bento`, `Rows`, `Table`, `Figures`, `Steps`, `Statement`, `Index`, `Offer`) and keep chrome quiet so every screen holds one clear idea (`~60–80` words outside UI mocks).

### Step 5: Polish & Stress-Test Tactile Feel
Apply precision interaction craft (or load [unslop-and-polish](modules/outcomes/unslop-and-polish/SKILL.md) for deep passes):
- Stress-test with worst-case data (long names, empty states, `0` and `999,999` counts, slow/error network states) and verify `0` layout shift on load and click.
- Tune perceived latency and game feel: `:active { transform: scale(0.97) }`, custom `ease-out` (`cubic-bezier(0.23, 1, 0.32, 1)`), never `ease-in`, never `scale(0)` starts, origin-aware popovers, `0` animation on 100x/day keyboard actions, interruptible springs on drags, `prefers-reduced-motion` parity, and `@media (hover: hover)` gating.

### Step 6: Mechanical, Real-Browser & Blind Critique Gates
Run BOTH deterministic auditors and inspect real screenshots across `390x844`, `768x1024`, `1280x800`, `1440x900`, and `1920x1080`:
```bash
python "<skill-dir>/scripts/audit_design.py" "<target_dir_or_file>" --strict
node "<skill-dir>/scripts/browser_audit.mjs" --dir "<dist_or_dir>" --screenshots .audit-shots --strict
```
Run a 60-second hostile pre-mortem + fresh-context blind critique against the named reference bar ([references/critique-and-quality-bar.md](references/critique-and-quality-bar.md)), fixing the single weakest axis before delivery. Claim pass ONLY after holding exit `0` on both scripts and inspecting rendered captures. Name one honest weak point or missing client asset in your final report.

## Route to Specialist Outcome Modules

Load ONLY the module(s) matching the active deliverable:

| Deliverable / Need | Module | Load When |
|---|---|---|
| **Reverse-Engineer Visual Taste / Clone Reference** | [reference-taste-extraction](modules/outcomes/reference-taste-extraction/SKILL.md) | Extracting taste from a URL/image/video/object into a live code canvas, explaining an effect, or verifying originality |
| **Unslop, Polish, Stress-Test & PR UI Audit** | [unslop-and-polish](modules/outcomes/unslop-and-polish/SKILL.md) | Removing AI slop (9 passes), running Emil's 5-step Polish pipeline, breaking UI with worst-case data, or auditing all states |
| **Scroll-Driven Films, Scrollytelling & Shader Gradients** | [scroll-and-motion-worlds](modules/outcomes/scroll-and-motion-worlds/SKILL.md) | Pinned scroll films, canvas frame scrubbing, Scroll World 3D dioramas, Lenis choreography, or custom shader gradients |
| **WebGL, Three.js 3D Materials, Liquid Glass & Shaders** | [webgl-3d-and-shaders](modules/outcomes/webgl-3d-and-shaders/SKILL.md) | Interactive 3D web scenes, PBR metals/wood/cloth/paper/water, liquid-glass refraction, or pointer-driven lighting |
| **Editorial SVG Diagrams, Arch Explainers & HTML Slides** | [editorial-diagrams-and-slides](modules/outcomes/editorial-diagrams-and-slides/SKILL.md) | 54 editorial SVG diagram types, code-backed architecture/PR explainers, or fixed `1920x1080` zero-dependency HTML decks |
| **Brand Systems, Visual Languages, Stacks & Libraries** | [brand-systems-and-components](modules/outcomes/brand-systems-and-components/SKILL.md) | `DESIGN.md`, 5 visual languages, 9 non-generic UI libraries, Tailwind v4/shadcn/React/Stitch, SVG spot art, or live HTML app-frames |
