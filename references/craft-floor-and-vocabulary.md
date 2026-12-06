# Hard Craft Floor & Precision Design Vocabulary

Read immediately before editing CSS, HTML, React/Vue/Svelte components, or motion code. Every rule below is non-negotiable unless explicitly scoped in [conflict-log.md](conflict-log.md).

---

## 1. Tokens, Color & Contrast Floor
- **100% tokenized:** declare all palette, surface, text, border, font, spacing, radius, and easing values in `:root` or Tailwind v4 `@theme`. Zero raw hex values or inline `font-family` strings inside components.
- **Perceptually uniform OKLCH ramps:** build 80–95% of UI from one subtly tinted neutral ramp (`C 0.005–0.02`, warm paper `#F2EEE6` on light, cool ink `#07080B` on dark—avoid raw `#000000`/`#FFFFFF` on editorial grounds). Keep dashboards/apps near-neutral so data carries color.
- **One accent hue in chrome:** reserve saturated color for primary action, active selection, focus rings, or one focal figure. Keep status hues (`danger`, `warning`, `success`, `info`) `>= 15°` OKLCH away from the accent; never encode meaning by color alone.
- **Verified rendered contrast:** `>= 4.5:1` WCAG AA (`>= APCA Lc 60–75`) for body text; `>= 3:1` (`>= Lc 45`) for large headings, icons, inputs, and focus rings against the actual composited background.
- **Absolute bans:** unmotivated purple-to-blue / purple-to-pink / cyan-on-dark gradients, neon card glows, rainbow per-card corner washes, multi-hue gradient text, and glowing decorative orbs/blobs.

## 2. Typography & Micro-Craft Floor
- **Ban convergence display faces on greenfield marketing:** never use `Inter`, `Roboto`, `Open Sans`, `Lato`, `Poppins`, `Montserrat`, or generic system fonts as marketing display faces. Cap at `<= 2–3` families (display + UI sans + optional mono for figures/code). On dense Operate apps, clean neutral sans (`Geist`, `Instrument Sans`, `IBM Plex Sans`, or project-locked family) outranks decorative serifs.
- **Scale & hierarchy:** size in `rem` with unitless `line-height` (`0.95–1.15` display, `1.2–1.3` headings, `1.5–1.6` body). Floor body and mobile inputs at `16px` (prevents iOS auto-zoom) and weights `>= 400` below `18px`. Drive hierarchy by **size and ink tone**, not shouting `800–900` weights.
- **Optical & numeric discipline:** `45–75ch` prose measure (`60–65ch` target), `text-wrap: balance` on headings, `text-wrap: pretty` on paragraphs, `font-variant-numeric: tabular-nums` on every counter/table/price, negative tracking (`-0.02em` to `-0.04em`) ONLY on large display text (never negative tracking on small UI text).
- **Ban AI typographic tics:** no uppercase tracked eyebrow labels over every section (use sentence case), no middle-dot meta chains (`Fast · Secure · Reliable`), no glued link arrows, no fake `New ✨` badges, no exclamation marks in UI copy, no single italic word crutch inside roman headings unless deliberately declared in a print/editorial register.
- **CJK & RTL readiness:** CJK uses `>= 12px` floor, `1.75–1.85` line-height, `letter-spacing: 0`, zero faux-italic/uppercase; RTL sets `dir="rtl"`, CSS logical properties (`margin-inline`, `padding-block`, `text-align: start`), mirrored directional icons, and zero letter-spacing on Arabic.

## 3. Layout, Surfaces & Responsiveness Floor
- **Zero horizontal overflow at `320px` and `200%` zoom (WCAG 1.4.4 / 1.4.10):** set `overflow-x: clip` on `html, body` (never `hidden`, never `100vw`); use `100svh`/`100dvh` over `100vh`; set `minmax(0, 1fr)` on grid tracks and `min-width: 0` on flex children; cap desktop containers at `1280–1440px` centered with equal left/right edges; write `calc(-1 * clamp(...))` instead of invalid `-clamp(...)`.
- **4px spacing rhythm & proximity grouping:** margins/paddings/gaps follow a `4px` grid. Group by negative space first (`>= 2x` between-group vs within-group gap), subtle surface step second, `1px` hairline (`6–10%` ink opacity) last. Never nest a card inside a card; never ship 3-equal icon-above-heading cards; never add thick decorative `border-left` accent stripes.
- **Concentric radii & clean depth:** `inner_radius = max(4px, outer_radius - padding)`. On dark surfaces, communicate elevation via surface steps + `1px` hairlines (not drop shadows). Outline non-transparent photos with `1px solid oklch(0 0 0 / 0.1)` (light) or `oklch(1 0 0 / 0.1)` (dark) at `outline-offset: -1px`. Never put captions or apologies under marketing visuals; put photo credits in one footer line.

## 4. Interaction, Accessibility & Physical Motion Floor
- **Semantic controls & focus:** native `<button>` for actions, `<a href>` for navigation, accessible names on every control, instant `:focus-visible` (`>= 3:1`, `2px solid`, `2px` offset), `scroll-padding-block-start` for sticky headers, `>= 24x24px` desktop / `>= 44x44px` mobile hit targets (`>= 8px` gap). Gate hover styles inside `@media (hover: hover)`.
- **Honest forms:** validate on blur/submit, never pre-disable submit (use `aria-disabled="true"` in flight), preserve user input on error, never block paste, never fabricate success toasts on un-wired forms.
- **Compositor-only motion:** animate ONLY `transform`, `opacity`, `clip-path`, or lightweight `filter`. Ban `transition: all` and layout-property animation (`width`, `height`, `top`, `left`, `margin`, `padding`).
- **Emil's motion laws:**
  - Frequency decides existence: `100x/day` keyboard/command actions get **zero** animation; frequent hover/list moves stay `<= 150ms`; dropdowns `150–250ms`; modals/drawers `200–450ms`; exits `60–75%` of enter duration.
  - Custom curves: `--ease-out: cubic-bezier(0.23, 1, 0.32, 1)` (entrances/feedback), `--ease-in-out: cubic-bezier(0.77, 0, 0.175, 1)` (on-screen morphs), `--ease-drawer: cubic-bezier(0.32, 0.72, 0, 1)` (sheets). **Never `ease-in`** on UI triggers.
  - Physical continuity: `:active { transform: scale(0.97) }`; never animate from `scale(0)` (start `>= 0.92` + `opacity: 0`); popovers scale from `transform-origin: var(--trigger-origin)` (modals stay centered); use interruptible springs for draggable gestures; honor `prefers-reduced-motion: reduce`; keep content visible with JS disabled.
- **Icons:** one consistent SVG icon library per surface (`16–18px`, `1.5px` stroke, `non-scaling-stroke`, inheriting text role color). Zero emojis as UI icons; zero hand-drawn approximations of real brand logos.

---

## 5. Precision UI/UX & Game-Feel Vocabulary (Deploy by Problem)

Use only the `2–4` terms that unlock a concrete implementation check for the active surface:
- **Input & forgiveness:** `touch tolerance`, `hysteresis` (prevent flicker at thresholds), `input buffering`, `coyote time`, `hover intent`, `gesture disambiguation`, `pointer capture / cancel`, `inertial scrolling`, `scroll snapping`, `rubber-banding`.
- **Responsiveness & continuity:** `perceived latency`, `optimistic UI`, `skeleton loading masking`, `p99 frame budget (1% lows)`, `interruptible spring`, `velocity continuity`, `object constancy`, `spatial continuity`, `scroll anchoring`, `scroll-position restoration`, `focus management`.
- **Cognition & perception:** `direct manipulation`, `natural mapping`, `affordance`, `signifiers`, `gulf of execution / evaluation`, `mode error`, `information scent`, `progressive disclosure`, `Fitts's law`, `Hick's law`, `figure-ground`, `salience`, `optical alignment / centering`, `glyph overshoot`, `golden path / teach by doing`.
- **AI-native interfaces:** `mixed-initiative interaction`, `adjustable autonomy`, `trust calibration` (clear provenance, undoable actions, explicit confidence/assumption markers).
