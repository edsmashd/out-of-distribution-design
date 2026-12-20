# Out-of-Distribution Design

An ambitious, anti-slop agent skill for building websites, product UIs, design systems, scroll-driven worlds, WebGL/3D scenes, editorial SVG diagrams, and zero-dependency HTML slide decks that break free of generic AI templates.

Works across **Antigravity**, **Claude Code**, **Codex**, **Cursor**, and **Gemini CLI**.

## What Makes It Different

- **Reference-First Taste Extraction:** bridges directly with `replicate-everything` to reverse-engineer any visual reference (URL, screenshot, poster, video, or physical object) into a live editable code canvas (`taste/<slug>/index.html`) before building.
- **Mode & Business-Kind Calibration:** separates `Persuade / Operate / Read / Experience` surfaces and `Tech` vs `Place/Product/Service` categories so shaders never land on local cafes and apps stay razor-sharp.
- **Quiet Chrome + 1–2 Signature Moments:** enforces a 5-line Direction contract, Template Check, and 3-way orthogonal divergence (`Restrained / Bold / Tail-Slot Wildcard`) on greenfield Scope A briefs.
- **Deterministic Floor + Real Browser QA:** bundles zero-dependency static anti-slop/motion/copy linting (`scripts/audit_design.py`) plus multi-viewport Chromium auditing (`scripts/browser_audit.mjs`).

## Architecture

- [SKILL.md](SKILL.md) — Core out-of-distribution design hub
- **References:** [craft-floor-and-vocabulary.md](references/craft-floor-and-vocabulary.md) | [critique-and-quality-bar.md](references/critique-and-quality-bar.md) | [conflict-log.md](references/conflict-log.md) | [provenance.md](references/provenance.md)
- **Specialist On-Demand Modules:**
  - [modules/outcomes/reference-taste-extraction/SKILL.md](modules/outcomes/reference-taste-extraction/SKILL.md) — Visual taste extraction into live code + originality audit
  - [modules/outcomes/unslop-and-polish/SKILL.md](modules/outcomes/unslop-and-polish/SKILL.md) — 9 ordered unslop passes + 5-step product polish pipeline + state-machine stress tests
  - [modules/outcomes/scroll-and-motion-worlds/SKILL.md](modules/outcomes/scroll-and-motion-worlds/SKILL.md) — Single-rAF/Lenis scroll films, canvas frame scrubbing, 3D scroll worlds, and shader gradients
  - [modules/outcomes/webgl-3d-and-shaders/SKILL.md](modules/outcomes/webgl-3d-and-shaders/SKILL.md) — Three.js PBR material craft, liquid glass, lighting, and DPR/context budgets
  - [modules/outcomes/editorial-diagrams-and-slides/SKILL.md](modules/outcomes/editorial-diagrams-and-slides/SKILL.md) — 54 editorial SVG diagram types, code-backed explainers, and fixed `1920x1080` HTML decks
  - [modules/outcomes/brand-systems-and-components/SKILL.md](modules/outcomes/brand-systems-and-components/SKILL.md) — `DESIGN.md`/OKLCH systems, 5 visual languages, non-generic component libraries, live HTML app-frames, and stack conventions
- **Auditors & Tests:** [scripts/audit_design.py](scripts/audit_design.py) | [scripts/browser_audit.mjs](scripts/browser_audit.mjs) | [tests/test_audit_design.py](tests/test_audit_design.py)

## Quick Start

Install into `~/.agents/skills/out-of-distribution-design`, then run the static and real-browser auditors on any frontend output:

```bash
python scripts/audit_design.py /path/to/your-site --strict
node scripts/browser_audit.mjs --dir /path/to/your-site --screenshots .audit-shots --strict
python tests/test_audit_design.py -v
```

## License

MIT + NO CLAUDE License (MITNC-1.0) — see [LICENSE](LICENSE) and [LICENSE-NOTICE.md](LICENSE-NOTICE.md).
