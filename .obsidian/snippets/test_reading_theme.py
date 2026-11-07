import re
import json

def test_reading_theme():
    # 1. Appearance check
    with open(".obsidian/appearance.json", "r") as f:
        app_conf = json.load(f)
    assert "01-reading-theme" in app_conf.get("enabledCssSnippets", []), "01-reading-theme not enabled"

    # 2. Reading theme CSS validation
    with open(".obsidian/snippets/01-reading-theme.css", "r") as f:
        css = f.read()

    # Balanced braces
    open_braces = css.count("{")
    close_braces = css.count("}")
    assert open_braces == close_braces, f"Unbalanced braces: {open_braces} vs {close_braces}"

    # No forbidden decorations (glows, gradients)
    clean_css = re.sub(r"/\*.*?\*/", "", css, flags=re.DOTALL)
    assert "gradient" not in clean_css.lower(), "Gradient property found!"
    assert "box-shadow: 0 0" not in clean_css.lower(), "Glow effect found!"
    assert "text-shadow" not in clean_css.lower(), "Glow effect found!"

    # Selector isolation / scoping
    def split_top_level_commas(s):
        parts, current, depth = [], [], 0
        for char in s:
            if char == "(":
                depth += 1
                current.append(char)
            elif char == ")":
                depth -= 1
                current.append(char)
            elif char == "," and depth == 0:
                parts.append("".join(current).strip())
                current = []
            else:
                current.append(char)
        if current:
            parts.append("".join(current).strip())
        return parts

    blocks = re.findall(r"([^{]+)\{([^}]+)\}", clean_css)
    for sel, _ in blocks:
        sel = sel.strip()
        if not sel:
            continue
        for s in split_top_level_commas(sel):
            if not s:
                continue
            assert ".theme-dark .markdown-preview-view" in s, f"Unscoped selector: {s}"

    # Semantic color requirements
    expected_colors = [
        ("#F3F4F6", "H1 / Document title white"),
        ("#C4B5FD", "H2 lavender"),
        ("#7DD3FC", "H3 cyan"),
        ("#7EE0C4", "H4 teal"),
        ("#F6C177", "H5 / Highlight amber"),
        ("#F38BA8", "H6 / Bold pink"),
        ("#89DCEB", "Inline code cyan"),
        ("#7AA2F7", "Link blue"),
        ("#93B5FA", "Link hover blue"),
        ("#E8C07A", "Tag amber text"),
        ("#C4A7E7", "Blockquote purple accent"),
        ("#7DCFB6", "Task teal accent"),
        ("#7F8591", "Property key / faint text"),
        ("#D6D8DE", "Body text / property value"),
        ("#111318", "Background dark"),
        ("#181B21", "Surface dark")
    ]
    for hex_code, desc in expected_colors:
        assert hex_code in css, f"Missing color {hex_code} ({desc})"

    print("ALL TESTS PASSED: 01-reading-theme.css is valid, isolated, and semantically compliant.")

if __name__ == "__main__":
    test_reading_theme()
