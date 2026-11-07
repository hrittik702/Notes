import re
import json

def test_editor_headings():
    # 1. Appearance check
    with open(".obsidian/appearance.json", "r") as f:
        app_conf = json.load(f)
    enabled = app_conf.get("enabledCssSnippets", [])
    assert "02-editor-headings" in enabled, "02-editor-headings not in enabledCssSnippets"
    assert "01-reading-theme" in enabled, "01-reading-theme not in enabledCssSnippets"
    assert "obsidian-pdf-master" in enabled, "obsidian-pdf-master not in enabledCssSnippets"
    print("✓ appearance.json properly enables all snippets")

    # 2. Editor Headings CSS validation
    with open(".obsidian/snippets/02-editor-headings.css", "r") as f:
        css = f.read()

    # Balanced braces
    open_braces = css.count("{")
    close_braces = css.count("}")
    assert open_braces == close_braces, f"Unbalanced braces: {open_braces} vs {close_braces}"
    print(f"✓ Braces balanced ({open_braces} blocks)")

    # Strip comments
    clean_css = re.sub(r"/\*.*?\*/", "", css, flags=re.DOTALL)

    # Check forbidden properties in heading rules
    forbidden_props = [
        "font-size", "font-family", "font-weight", "line-height",
        "margin", "padding", "letter-spacing", "text-decoration", "border"
    ]
    for prop in forbidden_props:
        assert f"{prop}:" not in clean_css, f"Forbidden property found in editor snippet: {prop}"
    print("✓ No forbidden typographic/geometry properties modified (only color is controlled)")

    # Check forbidden global variable overrides
    forbidden_vars = [
        "--text-normal:", "--text-muted:", "--background-primary:", "--background-secondary:"
    ]
    for var in forbidden_vars:
        assert var not in clean_css, f"Forbidden global variable override found: {var}"
    print("✓ No global variables overridden")

    # Check scoping
    def split_top_level_commas(s):
        parts, current, depth = [], [], 0
        for char in s:
            if char == "(": depth += 1; current.append(char)
            elif char == ")": depth -= 1; current.append(char)
            elif char == "," and depth == 0: parts.append("".join(current).strip()); current = []
            else: current.append(char)
        if current: parts.append("".join(current).strip())
        return parts

    blocks = re.findall(r"([^{]+)\{([^}]+)\}", clean_css)
    for sel, body in blocks:
        sel = sel.strip()
        if not sel: continue
        for s in split_top_level_commas(sel):
            if not s: continue
            assert ".theme-dark .markdown-source-view.mod-cm6" in s, f"Unscoped selector: {s}"
            assert "markdown-preview-view" not in s, f"Bleed into Reading View selector: {s}"
            assert "@media print" not in s, "Bleed into Print found"
    print(f"✓ All {len(blocks)} CSS blocks strictly scoped to .theme-dark .markdown-source-view.mod-cm6")

    # Semantic color requirements
    expected_colors = {
        "H1 White": "#F3F4F6",
        "H2 Lavender": "#C4B5FD",
        "H3 Cyan": "#7DD3FC",
        "H4 Teal": "#7EE0C4",
        "H5 Amber": "#F6C177",
        "H6 Pink": "#F38BA8"
    }
    for name, hex_code in expected_colors.items():
        assert hex_code in css, f"Missing color for {name}: {hex_code}"
        print(f"✓ {name} ({hex_code}) present")

    # Formatting marker check
    assert ".cm-formatting-header" in css, "Missing .cm-formatting-header rule"
    print("✓ Markdown syntax marker preservation rule present")

    print("\nALL EDITOR HEADING CHECKS PASSED!")

if __name__ == "__main__":
    test_editor_headings()
