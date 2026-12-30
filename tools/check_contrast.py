"""Measure WCAG 2.2 contrast ratios for UI tokens, hue badges and button states."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / ".docs" / "gameplan"

TOKENS = {
    "ink": "#1C2430", "text_primary": "#1E2733", "text_secondary": "#4F5D6C",
    "parchment": "#F3E7D3", "surface": "#F7EEDF", "surface_raised": "#FFF8EC",
    "bg_deep": "#16202B", "bg_mid": "#243545",
    "teal": "#2C7A78", "teal_dark": "#1F5B5A", "amber": "#D99B3D", "amber_pressed": "#B77B28", "button_pressed_text": "#10151C",
    "coral": "#C96A52", "success": "#2F6B3A", "warning": "#7A4E0F", "error": "#A63A4E",
    "disabled_surface": "#D8CDBD", "disabled_text": "#4F5359", "focus": "#2F7FD1",
    "white_cream": "#FFF8EC",
    "tide": "#2670A3", "sun": "#E3A72F", "rose": "#B63F5C", "leaf": "#5E9B52",
    "violet": "#7656A6", "dusk": "#3A4668", "hearth": "#8F603E",
}

PAIRS = [
    ("text_primary", "surface", 4.5, "body text on surface"),
    ("text_primary", "parchment", 4.5, "body text on parchment"),
    ("text_secondary", "surface", 4.5, "secondary text on surface"),
    ("text_secondary", "parchment", 4.5, "secondary text on parchment"),
    ("ink", "amber", 4.5, "primary button label on amber"),
    ("button_pressed_text", "amber_pressed", 4.5, "primary button pressed label"),
    ("disabled_text", "disabled_surface", 4.5, "disabled button label"),
    ("disabled_text", "surface", 4.5, "disabled text on surface"),
    ("surface", "bg_deep", 4.5, "cream text on deep HUD background"),
    ("surface", "bg_mid", 4.5, "cream text on mid background"),
    ("white_cream", "teal", 4.5, "cream text on teal button/chip"),
    ("white_cream", "teal_dark", 4.5, "cream text on dark teal"),
    ("teal_dark", "surface", 4.5, "teal label text on surface"),
    ("error", "surface", 4.5, "error text on surface"),
    ("warning", "surface", 4.5, "warning text on surface"),
    ("success", "surface", 4.5, "success text on surface"),
    ("focus", "surface", 3.0, "focus ring on surface (UI 3:1)"),
    ("focus", "bg_deep", 3.0, "focus ring on deep background (UI 3:1)"),
    ("ink", "surface", 4.5, "ink outline/text on surface"),
    ("ink", "sun", 4.5, "ink symbol on Sun hue (light hue)"),
    ("ink", "amber", 4.5, "ink symbol on Amber"),
    ("surface", "rose", 4.5, "cream symbol on Rose hue (dark hue)"),
    ("surface", "violet", 4.5, "cream symbol on Violet hue (dark hue)"),
    ("surface", "dusk", 4.5, "cream symbol on Dusk hue (dark hue)"),
    ("surface", "tide", 4.5, "cream symbol on Tide hue (dark hue)"),
    ("ink", "leaf", 4.5, "ink symbol on Leaf hue"),
    ("surface", "hearth", 4.5, "cream symbol on Hearth hue (dark hue)"),
]


def hex_to_rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) / 255.0 for i in (0, 2, 4))


def lum(h):
    def f(c):
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = hex_to_rgb(h)
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)


def ratio(a, b):
    la, lb = lum(a), lum(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


def main():
    rows = []
    fails = 0
    for fg, bg, threshold, use in PAIRS:
        r = ratio(TOKENS[fg], TOKENS[bg])
        ok = r >= threshold
        if not ok:
            fails += 1
        rows.append({"pair": f"{fg} on {bg}", "fg": TOKENS[fg], "bg": TOKENS[bg], "use": use,
                     "ratio": round(r, 2), "threshold": threshold, "result": "PASS" if ok else "FAIL"})
    out = {"standard": "WCAG 2.2 AA contrast ratios", "formula": "relative luminance per WCAG 2.x",
           "checked_pairs": len(rows), "fails": fails, "rows": rows}
    (DOCS / "data" / "contrast-results.json").write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    for row in rows:
        print(f"{row['result']} {row['ratio']:5.2f} (min {row['threshold']}) {row['pair']} — {row['use']}")
    print("PAIRS:", len(rows), "FAILS:", fails)
    assert fails == 0


if __name__ == "__main__":
    main()
