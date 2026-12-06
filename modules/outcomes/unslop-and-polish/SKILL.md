---
name: design-unslop-and-polish
description: "Eliminate generic AI-slop UI in 9 ordered passes and run Emil Kowalski's 5-step Polish pipeline (break-ui, fix-layout-shift, mobile-native, review-animations, design-eng) plus state-machine stress tests. Not for greenfield brand creation from scratch."
---

# Unslop, Polish & Component Hardening

## When to invoke
Use when cleaning up vibecoded/AI-looking screens, running a pre-ship polish sweep on an existing app, stress-testing UI components with worst-case data or full state machines, reviewing a UI PR diff for regressions, or refining mobile-native feel and animation craft.

## When NOT to invoke
Do NOT invoke to invent a brand-new site from a blank brief (`SKILL.md` Scope A) or to build standalone scroll films (`scroll-and-motion-worlds`) or SVG diagrams (`editorial-diagrams-and-slides`).

## 1. Triage Slop Severity First (Preserve Real Brands)
Render the live UI first (`browser_audit.mjs` or dev server) so you judge rendered pixels, not just JSX/CSS:
- **Heavy slop** (glows, purple gradients, emoji labels, random spacing, hype copy): run the full **9-Pass Unslop Sequence** below.
- **Light slop** (mostly coherent design with a few rough edges): **Polish mode**—preserve existing palette, type, and layout; run the **5-Step Polish Pipeline**.
- **No slop:** state so plainly and propose at most `2–3` surgical refinements with exact values. Never redesign a strong screen just to look busy.
- **Rule:** never rename the product, delete real features, swap one trend for another (e.g., neon -> glassmorphism), or erase a genuine non-slop brand identity.

## 2. The 9 Ordered Unslop Passes (Finish Each Layer Before the Next)
Run in strict dependency order (spacing governs reading rhythm; copy governs headline size and layout; visuals and motion fit a screen that already works still):
1. **Spacing:** snap margins/paddings/gaps onto the `4px` scale (`24–32px` page edge, `20–24px` cards, `16px` compact panels, `32–36px` sidebar rows with `2–4px` gap). Align icons, labels, and right-aligned numbers into clean vertical columns.
2. **Color:** collapse surfaces into one subtly tinted neutral ramp (`graphite`, `warm`, or `ink`), 3 text roles (`primary`, `secondary`, `muted`), `1px` hairlines (`6–10%` ink opacity), and **one** accent in chrome. Strip hue gradients, gradient text, colored shadows/glows, and background blobs.
3. **Icons:** replace every UI emoji with one consistent line-icon library (`16–18px`, `1.5px` stroke, fixed icon-box width, inheriting text role color). Drop decorative title icons.
4. **Copy:** cut hype words (`supercharge`, `seamless`, `unlock`, `magic`, `AI-powered`), exclamation marks, greeting headlines (`Welcome back! 👋`), trailing periods on labels/buttons, fake `New ✨`/`PRO` pills, and unverified metrics. Give comparisons explicit baselines (`+12% vs last month`).
5. **Type:** sentence case everywhere (kill tracked `UPPERCASE` labels), max `2` weights (`400`/`500`, rare `600`), `tabular-nums` in one consistent number format, zero negative tracking on small text.
6. **Layout:** keep true app proportions (don't shrink dashboards into narrow centered cards); vary card widths and visual hierarchy (one main focal chart + smaller secondary list/table, never identical stat-card rows with decorative sparklines).
7. **Details:** enforce concentric nested radii (`inner = outer - padding >= 4`), crisp keycaps for shortcuts, quiet mono counts instead of glowing pills, clear table row states (header / default / selected / focus), and 1 signature detail.
8. **Visuals:** delete decorative orbs/cubes/robots; show real product previews with plausible data, rendered domain objects, or a real hero scene with calm negative space behind text.
9. **Motion:** kill purposeless loops (`animate-pulse` on static items, breathing glows, `hover:scale` card jumps, `transition: all`). Keep only purposeful compositor transitions (`transform`, `opacity`, `color`).

## 3. Emil's 5-Step Product Polish Pipeline (Run in Order)
Execute sequentially, verifying fixes after each step:
1. **`break-ui` (Worst-Case Data Stress):** inject a temporary dev toggle or test harness feeding extreme strings (60-char unbroken names/emails, 1-letter titles, 0 items, 10,000 items, missing avatars, slow/failed fetches). Fix every truncation (`min-width: 0`, `overflow-wrap: anywhere`), wrap, and empty/error state.
2. **`fix-layout-shift` (Zero CLS):** eliminate jumps on load **and** after clicks—reserve explicit `aspect-ratio`/dimensions on images, match font fallback metrics, reserve space for dynamic badges/banners/errors, and keep inline buttons constant width during loading spinners.
3. **`mobile-native` (Native Phone Feel):** `>= 16px` input font-size (stops iOS zoom), `env(safe-area-inset-*)` padding on fixed bars, `100dvh`/`100svh`, `@media (hover: hover)` hover gating, `touch-action: manipulation`, `-webkit-tap-highlight-color: transparent`, `overscroll-behavior: contain` on drawers/sheets, `>= 44x44px` tap targets.
4. **`review-animations` (Motion Audit):** strip motion from `100x/day` keyboard actions; replace `ease-in` with custom `--ease-out`; replace `scale(0)` with `scale(0.95) + opacity: 0`; anchor popover `transform-origin` to trigger; verify `< 300ms` UI timing (modals/sheets `<= 500ms`); verify interruptible springs on drag gestures and `prefers-reduced-motion`.
5. **`design-eng` & `state-machine` Sweep:** render every code-reachable component state (`default`, `hover`, `active scale(0.97)`, `focus-visible`, `disabled`, `loading`, `error`, `empty`, `selected`) side-by-side; skip tooltip open delay after the first open tooltip in a toolbar.

## 4. Required Review Deliverable Format
Report every UI review or polish pass in a single compact markdown table plus recheck proof:

| Before | After | Why |
|---|---|---|
| `transition: all 300ms` | `transition: transform 160ms cubic-bezier(0.23,1,0.32,1)` | Compositor-only crisp response; zero layout thrash |
