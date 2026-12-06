#!/usr/bin/env python3
"""Deterministic anti-slop, floor, motion, and copy auditor for out-of-distribution-design.

Zero external dependencies (Python 3 stdlib only). Audits HTML, CSS, SCSS, JSX,
TSX, Vue, Svelte, and Astro outputs before real-browser verification.
"""

import argparse
import json
import os
import re
import sys
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any, Dict, List, Optional, Set

FRONTEND_EXTS: Set[str] = {".html", ".htm", ".css", ".scss", ".jsx", ".tsx", ".vue", ".svelte", ".astro"}
SKIP_DIRS: Set[str] = {
    ".git", "node_modules", ".next", "dist", "build", "out", ".nuxt", ".svelte-kit", ".astro", "__pycache__", ".venv", "venv"
}

TRANSITION_ALL_RE = re.compile(r"(?:\btransition\s*:\s*all\b|\btransition-all\b)", re.IGNORECASE)
LAYOUT_TRANSITION_RE = re.compile(
    r"\btransition(?:-property)?\s*:[^;\n}]*\b(width|height|top|left|margin|padding)\b", re.IGNORECASE
)
SCALE_ZERO_RE = re.compile(r"\bscale(?:3d)?\s*\(\s*0(?:\.0+)?(?:\s*,\s*0(?:\.0+)?)?\s*\)", re.IGNORECASE)
EASE_IN_ONLY_RE = re.compile(r"\b(?:transition|animation)[^;\n}]*\bease-in\b(?!-out)", re.IGNORECASE)
OUTLINE_NONE_RE = re.compile(r"(?:\boutline\s*:\s*(?:none|0)\b|\boutline-none\b)", re.IGNORECASE)
FOCUS_GUARD_RE = re.compile(r"(?:focus-visible|box-shadow\s*:|ring-\d)", re.IGNORECASE)
VIEWPORT_HAZARD_RE = re.compile(r"(?:\b100vw\b|\bw-screen\b|maximum-scale\s*=\s*1\b|user-scalable\s*=\s*no\b)", re.IGNORECASE)
ROOT_OVERFLOW_HIDDEN_RE = re.compile(r"(?:^|[\s,}])(?:html|body)\s*\{[^}]*overflow-x\s*:\s*hidden\b", re.IGNORECASE | re.DOTALL)
NEGATED_CSS_FN_RE = re.compile(r"(?<![A-Za-z0-9_])-(?:clamp|min|max)\s*\(", re.IGNORECASE)
HARDCODED_HEX_TW_RE = re.compile(r"\b(?:bg|text|border|ring|fill|stroke)-\[#[0-9a-fA-F]{3,8}\]")
SLOP_GRADIENT_TW_RE = re.compile(
    r"\bfrom-(?:purple|violet|indigo)-\d{2,3}\b[^\n\"'`]*\bto-(?:pink|fuchsia|purple|blue|cyan)-\d{2,3}\b", re.IGNORECASE
)
SLOP_GRADIENT_CSS_RE = re.compile(
    r"linear-gradient\([^)]*(?:#[6-9a-f][0-5][0-9a-f]{4}|purple|violet)[^)]*(?:#[0-6][0-9a-f]{2}[8-9a-f][0-9a-f]{2}|blue|pink|fuchsia|cyan)",
    re.IGNORECASE,
)
GRADIENT_TEXT_RE = re.compile(r"(?:background-clip\s*:\s*text|bg-clip-text)", re.IGNORECASE)
EMOJI_UI_RE = re.compile(r"<(?:h[1-6]|button|a|span|label|li)[^>]*>[^<]*[\U0001F300-\U0001FAFF\u2728\U0001F680]", re.IGNORECASE)
HYPE_COPY_RE = re.compile(
    r"\b(?:supercharge|revolutionize|game-changing|unlock\s+the\s+power|lorem\s+ipsum|welcome\s+back,\s+[A-Z]\w*!)\b",
    re.IGNORECASE,
)
ANIMATION_DECL_RE = re.compile(r"(?:@keyframes\b|\banimation\s*:|\btransition\s*:|\banimate-[a-z])", re.IGNORECASE)
REDUCED_MOTION_RE = re.compile(r"prefers-reduced-motion|motion-reduce:", re.IGNORECASE)
FOCUS_VISIBLE_RE = re.compile(r":focus-visible|focus-visible:", re.IGNORECASE)


@dataclass
class DesignIssue:
    severity: str
    code: str
    path: str
    line: int
    message: str


def _line_no(text: str, pos: int) -> int:
    return text.count("\n", 0, pos) + 1


def audit_target(target: Path) -> Dict[str, Any]:
    root = target.resolve()
    files: List[Path] = []
    if root.is_file():
        files = [root]
        base = root.parent
    else:
        base = root
        for dp, dns, fns in os.walk(root):
            dns[:] = sorted(d for d in dns if d not in SKIP_DIRS)
            for fn in sorted(fns):
                fp = Path(dp) / fn
                if fp.suffix.lower() in FRONTEND_EXTS:
                    files.append(fp)

    issues: List[DesignIssue] = []
    any_anim = False
    any_reduced_motion = False
    any_focus_visible = False

    for fp in files:
        rel = fp.relative_to(base).as_posix()
        text = fp.read_text(encoding="utf-8", errors="replace")

        if ANIMATION_DECL_RE.search(text):
            any_anim = True
        if REDUCED_MOTION_RE.search(text):
            any_reduced_motion = True
        if FOCUS_VISIBLE_RE.search(text):
            any_focus_visible = True

        for rx, sev, code, msg in (
            (TRANSITION_ALL_RE, "ERROR", "TRANSITION_ALL", "Ban 'transition: all' / 'transition-all'; animate explicit compositor properties"),
            (LAYOUT_TRANSITION_RE, "ERROR", "LAYOUT_ANIMATION", "Do not transition layout properties (width/height/top/left/margin/padding)"),
            (SCALE_ZERO_RE, "ERROR", "SCALE_ZERO_START", "Never animate from scale(0); start >= scale(0.92) + opacity: 0"),
            (EASE_IN_ONLY_RE, "WARNING", "EASE_IN_UI", "Avoid ease-in on UI triggers; use custom ease-out cubic-bezier(0.23,1,0.32,1)"),
            (VIEWPORT_HAZARD_RE, "ERROR", "VIEWPORT_HAZARD", "Avoid 100vw / w-screen / zoom locks that break 320px reflow or a11y zoom"),
            (ROOT_OVERFLOW_HIDDEN_RE, "ERROR", "ROOT_OVERFLOW_HIDDEN", "Use 'overflow-x: clip' on html/body instead of 'overflow-x: hidden'"),
            (NEGATED_CSS_FN_RE, "ERROR", "INVALID_NEGATED_CSS_FN", "CSS ignores '-clamp()'/'-min()'/'-max()'; use 'calc(-1 * clamp(...))'"),
            (HARDCODED_HEX_TW_RE, "WARNING", "HARDCODED_HEX_TOKEN", "Route colors through semantic :root / @theme tokens instead of raw hex utilities"),
            (SLOP_GRADIENT_TW_RE, "ERROR", "AI_SLOP_GRADIENT", "Banned generic AI purple/indigo-to-pink/blue/cyan gradient"),
            (SLOP_GRADIENT_CSS_RE, "ERROR", "AI_SLOP_GRADIENT", "Banned generic AI purple/violet-to-blue/pink/cyan CSS gradient"),
            (GRADIENT_TEXT_RE, "WARNING", "GRADIENT_TEXT", "Avoid gradient text unless explicitly declared in an expressive hero direction"),
            (EMOJI_UI_RE, "ERROR", "EMOJI_AS_UI_ICON", "Replace UI emoji with a consistent SVG icon library (16-18px, 1.5px stroke)"),
            (HYPE_COPY_RE, "ERROR", "AI_HYPE_COPY", "Cut generic AI hype/placeholder copy ('supercharge', 'revolutionize', 'Lorem ipsum', greetings)"),
        ):
            for m in rx.finditer(text):
                issues.append(DesignIssue(sev, code, rel, _line_no(text, m.start()), msg))

        for m in OUTLINE_NONE_RE.finditer(text):
            ctx = text[max(0, m.start() - 120) : min(len(text), m.end() + 160)]
            if not FOCUS_GUARD_RE.search(ctx):
                issues.append(
                    DesignIssue(
                        "ERROR",
                        "REMOVED_FOCUS_RING",
                        rel,
                        _line_no(text, m.start()),
                        "Removed focus outline without an explicit :focus-visible replacement",
                    )
                )

    if files and any_anim and not any_reduced_motion:
        issues.append(
            DesignIssue("ERROR", "MISSING_REDUCED_MOTION", ".", 0, "Animations declared without prefers-reduced-motion support")
        )
    if files and not any_focus_visible:
        issues.append(
            DesignIssue("WARNING", "MISSING_FOCUS_VISIBLE", ".", 0, "No explicit :focus-visible styling found across frontend files")
        )

    errors = sum(1 for i in issues if i.severity == "ERROR")
    warnings = sum(1 for i in issues if i.severity == "WARNING")
    return {
        "root": root.as_posix(),
        "files_scanned": len(files),
        "passed": errors == 0,
        "summary": {"error_count": errors, "warning_count": warnings},
        "issues": [asdict(i) for i in issues],
    }


def render_md(rep: Dict[str, Any]) -> str:
    s = rep["summary"]
    status = "PASS" if rep["passed"] else "FAIL"
    lines = [
        f"# Design Craft Floor Audit: {status}",
        "",
        f"- **Target:** `{rep['root']}` ({rep['files_scanned']} files)",
        f"- **Errors:** {s['error_count']} | **Warnings:** {s['warning_count']}",
    ]
    if rep["issues"]:
        lines.extend(["", "| Severity | Code | Path:Line | Detail |", "|---|---|---|---|"])
        for i in rep["issues"]:
            loc = f"{i['path']}:{i['line']}" if i["line"] else i["path"]
            lines.append(f"| {i['severity']} | `{i['code']}` | `{loc}` | {i['message']} |")
    else:
        lines.extend(["", "All static craft-floor, anti-slop, motion, and copy checks passed."])
    return "\n".join(lines)


def main(argv: Optional[List[str]] = None) -> int:
    ap = argparse.ArgumentParser(description="Audit frontend code against out-of-distribution-design floor & anti-slop rules.")
    ap.add_argument("path", nargs="?", default=".", help="File or directory to audit")
    ap.add_argument("--strict", action="store_true", help="Exit 1 on any ERROR")
    ap.add_argument("--fail-on-warnings", action="store_true", help="Also fail on WARNINGs under --strict")
    ap.add_argument("--format", choices=("md", "json"), default="md")
    args = ap.parse_args(argv)

    target = Path(args.path)
    if not target.exists():
        print(f"Error: path does not exist: {target}", file=sys.stderr)
        return 2

    rep = audit_target(target)
    print(json.dumps(rep, indent=2) if args.format == "json" else render_md(rep))

    if args.strict:
        if rep["summary"]["error_count"] > 0:
            return 1
        if args.fail_on_warnings and rep["summary"]["warning_count"] > 0:
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
