# Six-Axis Critique, Reference Bar & Verification Gates

Read at Step 6 before shipping any design artifact. Never self-certify a design from code reading alone.

---

## 1. Five Mandatory Pre-Handoff Gates

| Gate | Requirement | Proof Artifact |
|---|---|---|
| **1. Deterministic Floor** | `python "<skill-dir>/scripts/audit_design.py" <target> --strict` exits `0` | Raw CLI stdout (`0` errors) |
| **2. Real Browser Audit** | `node "<skill-dir>/scripts/browser_audit.mjs" --dir <dir> --screenshots .audit-shots --strict` exits `0` | Exit `0` + `0` console errors + `0` broken images/fonts + `0` horizontal overflow at `320px/390px/768px/1280px/1440px/1920px` |
| **3. Hero & First-Screen Proof** | Above-the-fold framing verified visually at `1280x800` and `390x844` (headline, value proof, CTA, focal visual visible without scrolling; zero dead empty band) | Inspected desktop & mobile hero PNGs |
| **4. Worst-Case & State Proof** | Verified keyboard Tab focus ring, hover/active/disabled states, empty/loading/error states, and worst-case long-string wrapping | Checked state captures or DOM probe output |
| **5. Fresh-Context Critique** | Blind/fresh review against the named external reference bar (`figma.com`, `linear.app`, `stripe.com`, `x.ai`, or extracted `taste/` reference) | Weakest axis named + repaired (or explicitly labeled `self-review` if single-context) |

---

## 2. Six-Axis Craft Rubric (Score 1–10 Each; Floor >= 8)

Grade every candidate (or final build) across six concrete axes and **name the single weakest axis** to repair before handoff:

1. **Specificity (Template Check):** Could you swap the brand name for a competitor's and keep the layout/copy unchanged? Does the page showcase the real product, world, and 1–2 signature moments?
2. **Visual Hierarchy & Reading Rhythm:** Does the eye land on the focal element in `< 1` second? Are section structures varied, left/right edges equal, and screens uncluttered (`~60–80` words outside UI mocks)?
3. **Typography & Micro-Craft:** Optical alignment, tabular numbers, deliberate tracking/leading, zero convergence display faces on marketing, concentric radii, crisp `1px` hairlines.
4. **Restraint & Chrome Quietness:** Are navigation, cards, borders, and surfaces quiet so the signature moment/data/media shines? Zero decorative glows, fake badges, or competing accents.
5. **Tactile Feel & Motion Discipline:** Instant press feedback (`scale(0.97)`), zero `ease-in`, zero `scale(0)`, zero layout shift (`CLS = 0`), zero unnecessary animation on high-frequency controls, full `prefers-reduced-motion` parity.
6. **Accessibility & Multi-Viewport Resilience:** Verified contrast (`>= 4.5:1` / `3:1`), instant `:focus-visible`, `44x44px` mobile hit targets, clean `320px` reflow and `200%` zoom, honest copy/forms.

---

## 3. 60-Second Hostile Pre-Mortem

Before locking the final design, answer sharply:
> *Assume a senior design director opened this site on an iPhone and a 1440px laptop and closed the tab in 5 seconds. What were the top 2 things that gave away "AI-generated" or felt broken?*

Fix both before delivering.

---

## 4. Failure Recovery Ladder (Max 3 Fix Rounds)
- **Round 1:** Fix all deterministic `audit_design.py` and `browser_audit.mjs` errors (overflow, missing alt/labels, contrast, console errors, broken assets).
- **Round 2:** Fix visual screenshot defects in priority order: (1) hero fold framing & visual scale, (2) typography/alignment/spacing rhythm, (3) chrome quietness & signature moment richness, (4) mobile stacking & hit targets.
- **Round 3:** Re-run both scripts + re-capture screenshots. If any visual issue persists after 3 rounds, stop patching CSS tweaks—replan the broken section structure or disclose the exact limitation honestly in `Needs you`.
