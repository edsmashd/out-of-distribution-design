---
name: design-scroll-and-motion-worlds
description: "Build scroll-driven storytelling sites, pinned scroll films, canvas frame-scrubbed 3D dioramas, layered parallax worlds, and custom shader gradients using measured single-rAF/Lenis craft and checkpoint QA. Not for standard SaaS dashboards or static docs."
---

# Scroll-Driven Worlds, Scrollytelling & Shader Gradients

## When to invoke
Use when building a flagship launch page, interactive case study, portfolio, or brand narrative centered on **one choreographed scroll moment** (pinned scroll film, scrubbed canvas frame sequence, layered parallax world, self-drawing SVG route, sideways scroll reel, or custom shader gradient stage).

## When NOT to invoke
Do NOT invoke for dense operational apps/dashboards (`Operate` mode), docs (`Read` mode), local places/cafes better served by crisp photography, or pages where every card merely fades in on scroll.

## 1. The Core Scroll Law
**One scroll moment, real media, a quiet ground.** Name the single scroll moment in one sentence before writing code (*"scrolling cranes the camera from the exterior courtyard into the workshop bench"*). If you cannot state it in one sentence, do not build a pinned scroll stage. Keep everything else calm so that one moment lands with unmistakable weight.

## 2. Measured Engine Architecture (Single Loop, Zero Scroll-Jacking)
- **One `requestAnimationFrame` loop runs the page:** advance Lenis (`lerp: 0.09`) inside one shared rAF loop and let each section compute normalized progress `p in [0, 1]` directly to DOM/canvas styles. **Never route scroll progress through React/framework state** (`setState` on scroll destroys `p99` frame times). Never combine two scroll libraries or layer CSS `transition` on a property written every frame by scroll.
- **Stage heights in `svh`:** use `200svh–450svh` for a single pinned beat and `~600svh` for a full scrubbed film. Using `svh` prevents mobile address-bar resizes from breaking scroll math.
- **Hand off cleanly with an apron:** end every pinned stage with a solid apron block matching the next section's ground so the stage lifts cleanly with zero seam or flash.
- **One heavy medium per viewport:** never stack a frame-scrubbed canvas, live WebGL shader, and multi-layer parallax simultaneously in the same screen.

## 3. Choosing the Scroll Medium

| Medium | Best For | Key Implementation Invariants |
|---|---|---|
| **Canvas Frame-Scrubbed Film / Scroll World** | Pre-rendered 3D fly-throughs, AI video dioramas, hardware/product rotations | Decode WebP frame sequence into an array and draw by index on `<canvas>` (never scrub `<video>.currentTime` directly—async seeks stutter under fast scroll). Preload opening frames first + progressive chunk loading + speed-ramp monotone curve so key beats hold longer. |
| **Layered Parallax Cutouts** | Editorial worlds, illustrated stories, architectural depth | Cut all depth layers from **one master render/composition** so aspect crop stays locked across widths; translate compositor-only `transform: translate3d(...)` with calibrated depth multipliers. |
| **Self-Drawing SVG Path / Trajectory** | Journeys, routes, process storytelling | Animate `stroke-dashoffset` directly from normalized scroll progress; sync chapter callouts cleanly inside non-overlapping progress windows. |
| **Horizontal Scrub Reel** | Galleries, collections, editorial lookbooks | Pin stage (`sticky top-0 h-[100svh] overflow-hidden`) and translate horizontal track by exact measured `(trackWidth - viewportWidth) * p`; verify reverse scroll and mobile fallback. |
| **Shader Gradients (WebGL/Canvas)** | Atmospheric tech/creative heroes | Restrict to `Tech` / `Experience` surfaces; cap `devicePixelRatio <= 2`, pause offscreen via `IntersectionObserver`, and provide a crisp static CSS gradient fallback for WebGL failure or `prefers-reduced-motion`. |

## 4. Dual-Cut Media & Timed Motion Curves
- **Two cuts for full-bleed visuals:** ship landscape (`d`) and portrait (`m`) media variants (`<picture>` or aspect switch) so phones get an intentional composition instead of a ruined crop. Store assets locally in `public/`—never hotlink external library URLs.
- **Timed micro-motion curves (outside scroll-scrubbed properties):**
  - Primary entrances: `cubic-bezier(0.16, 1, 0.3, 1)` (`600–800ms`)
  - Soft reveals: `cubic-bezier(0.22, 1, 0.36, 1)`
  - Crisp swaps: `cubic-bezier(0.2, 0.7, 0.1, 1)` (`250–400ms`)
  - Hovers: `200ms` (gated under `@media (hover: hover)`)
- **Non-negotiable accessibility & fallback:** under `prefers-reduced-motion: reduce`, disable Lenis smoothing, stop ambient loops, keep scroll states legible, and show final entrance states immediately. Reveal targets must stay visible when JS is disabled (hide only after `html.js` mounts).

## 5. Checkpoint Scroll Verification (Mandatory)
Never judge a scroll-driven site from the top viewport alone:
1. Capture screenshots across **`0%`, `20%`, `40%`, `60%`, `80%`, `100%`** scroll progress on BOTH desktop (`1440x900`) and phone (`390x844`).
2. Verify reverse scrolling restores exact initial states with zero stuck opacities, zero dead black/empty frames, zero text collision over busy media, and zero horizontal overflow.
3. Inspect the peak scroll moment frame beside your named reference bar before handing off.
