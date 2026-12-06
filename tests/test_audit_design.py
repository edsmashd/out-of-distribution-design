#!/usr/bin/env python3
"""Known-bad-first and known-good tests for design-craft/scripts/audit_design.py."""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parent.parent
SCRIPT = SKILL_ROOT / "scripts" / "audit_design.py"
sys.path.insert(0, str(SKILL_ROOT / "scripts"))

import audit_design  # noqa: E402


class TestAuditDesign(unittest.TestCase):
    def test_known_bad_ai_slop_page_fails_strict(self) -> None:
        slop_html = """<!doctype html>
<html lang="en">
<head>
<style>
  html, body { overflow-x: hidden; width: 100vw; }
  .card {
    transition: all 300ms ease-in;
    margin-top: -clamp(1rem, 2vw, 3rem);
    background: linear-gradient(90deg, purple, cyan);
  }
  .modal-enter { transform: scale(0); transition: height 250ms ease-in; }
  button { outline: none; }
</style>
</head>
<body>
  <h1 class="bg-clip-text from-purple-500 to-pink-500">Supercharge Your Workflow 🚀</h1>
  <button>✨ Unlock the power</button>
</body>
</html>
"""
        with tempfile.TemporaryDirectory() as td:
            f = Path(td) / "index.html"
            f.write_text(slop_html, encoding="utf-8")
            rep = audit_design.audit_target(f)
            codes = {i["code"] for i in rep["issues"]}
            self.assertFalse(rep["passed"])
            for expected in (
                "TRANSITION_ALL",
                "LAYOUT_ANIMATION",
                "SCALE_ZERO_START",
                "VIEWPORT_HAZARD",
                "ROOT_OVERFLOW_HIDDEN",
                "INVALID_NEGATED_CSS_FN",
                "AI_SLOP_GRADIENT",
                "EMOJI_AS_UI_ICON",
                "AI_HYPE_COPY",
                "REMOVED_FOCUS_RING",
                "MISSING_REDUCED_MOTION",
            ):
                self.assertIn(expected, codes, f"Missing expected slop code {expected}; got {codes}")

            proc = subprocess.run([sys.executable, str(SCRIPT), str(f), "--strict"], capture_output=True, text=True)
            self.assertEqual(proc.returncode, 1)

    def test_clean_crafted_page_passes_strict(self) -> None:
        clean_html = """<!doctype html>
<html lang="en">
<head>
<style>
  :root {
    --bg-canvas: oklch(0.96 0.01 80);
    --ink-primary: oklch(0.20 0.01 80);
    --accent: oklch(0.55 0.16 32);
    --ease-out: cubic-bezier(0.23, 1, 0.32, 1);
  }
  html, body { overflow-x: clip; background: var(--bg-canvas); color: var(--ink-primary); }
  .btn {
    margin-top: calc(-1 * clamp(0.5rem, 1vw, 1rem));
    transition: transform 160ms var(--ease-out), opacity 160ms var(--ease-out);
  }
  .btn:active { transform: scale(0.97); }
  .btn:focus-visible { outline: 2px solid var(--accent); outline-offset: 2px; }
  .popover { transform: scale(0.95); opacity: 0; }
  @media (prefers-reduced-motion: reduce) {
    .btn { transition: none; }
  }
</style>
</head>
<body>
  <main>
    <h1>Measured ceramic tableware fired in small batches</h1>
    <button class="btn" type="button">Order winter firing</button>
  </main>
</body>
</html>
"""
        with tempfile.TemporaryDirectory() as td:
            f = Path(td) / "index.html"
            f.write_text(clean_html, encoding="utf-8")
            proc = subprocess.run(
                [sys.executable, str(SCRIPT), str(f), "--strict", "--fail-on-warnings"],
                capture_output=True,
                text=True,
            )
            self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)


if __name__ == "__main__":
    unittest.main()
