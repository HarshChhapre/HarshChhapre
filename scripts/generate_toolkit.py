
from pathlib import Path
from urllib.request import urlopen
from xml.sax.saxutils import escape
import xml.etree.ElementTree as ET


# Project directories
ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
ICONS = ASSETS / "icons"

ICONS.mkdir(parents=True, exist_ok=True)


# Neural Violet design system
BACKGROUND = "#100d1c"
SURFACE = "#221b36"
ACCENT = "#a78bfa"
TEXT = "#ede9fe"
BORDER = "#514366"


# Confirmed technical skills
SKILLS = {
    "Programming Languages": [
        ("Python", "python"),
        ("Java", "java"),
    ],

    "AI, ML & Data Science": [
        ("NumPy", "numpy"),
        ("Pandas", "pandas"),
        ("Matplotlib", "matplotlib"),
        ("Scikit-learn", "scikitlearn"),
        ("PyTorch", "pytorch"),
    ],

    "Web & Application Development": [
        ("HTML", "html5"),
        ("CSS", "css3"),
        ("Streamlit", "streamlit"),
    ],

    "Databases & Query Language": [
        ("SQL", "azuresqldatabase"),
        ("MySQL", "mysql"),
    ],

    "Development Tools": [
        ("Git", "git"),
        ("GitHub", "github"),
        ("VS Code", "vscode"),
        ("PyCharm", "pycharm"),
    ],
}


# Download and cache technology icons
def get_icon(slug):
    icon_path = ICONS / f"{slug}.svg"

    if icon_path.exists():
        return icon_path.read_text(encoding="utf-8")

    for variant in ["plain", "original"]:

        url = (
            "https://cdn.jsdelivr.net/gh/devicons/"
            f"devicon@latest/icons/{slug}/"
            f"{slug}-{variant}.svg"
        )

        try:
            with urlopen(url, timeout=10) as response:
                content = response.read().decode("utf-8")

            ET.fromstring(content)

            icon_path.write_text(
                content,
                encoding="utf-8"
            )

            print(f"Downloaded: {slug}")
            return content

        except Exception:
            continue

    print(f"Using fallback for: {slug}")
    return None


# Convert an icon into an embedded SVG
def render_icon(name, slug, x, y):
    content = get_icon(slug)

    if content is None:
        return f'''
        <text x="{x + 22}" y="{y + 27}"
              text-anchor="middle"
              font-size="13"
              fill="{ACCENT}">
          {escape(name[:3])}
        </text>
        '''

    root = ET.fromstring(content)

    root.set("x", str(x))
    root.set("y", str(y))
    root.set("width", "44")
    root.set("height", "44")

    # Recolor technology icons
    for element in root.iter():
        fill = element.get("fill")
        stroke = element.get("stroke")

        if fill and fill != "none":
            element.set("fill", "#c4b5fd")

        if stroke and stroke != "none":
            element.set("stroke", "#c4b5fd")

        # Remove inline styles that may override colors
        style = element.get("style")

        if style:
            properties = []

            for prop in style.split(";"):
                key, sep, value = prop.partition(":")

                if key.strip() in ("fill", "stroke"):
                    if value.strip() != "none":
                        value = "#c4b5fd"

                if sep:
                    properties.append(f"{key}:{value}")

            element.set("style", ";".join(properties))

    root.set("fill", "#c4b5fd")

    return ET.tostring(root, encoding="unicode")


# Generate the complete toolkit graphic
def generate_toolkit():

    width = 900
    card_height = 150
    gap = 12

    height = len(SKILLS) * (card_height + gap) - gap

    svg = [
        f'''
        <svg xmlns="http://www.w3.org/2000/svg"
             width="{width}"
             height="{height}"
             viewBox="0 0 {width} {height}">

        <title>Harsh Chhapre - Technical Toolkit</title>
        '''
    ]

    for index, (category, technologies) in enumerate(
        SKILLS.items()
    ):

        y = index * (card_height + gap)

        # Category card
        svg.append(f'''
        <rect x="1" y="{y + 1}"
              width="898" height="{card_height - 2}"
              rx="12"
              fill="{SURFACE}"
              stroke="{BORDER}"/>

        <text x="25" y="{y + 28}"
              fill="{ACCENT}"
              font-family="monospace"
              font-size="13"
              letter-spacing="1">
          {index + 1:02d} / {escape(category.upper())}
        </text>
        ''')

        # Technology icons and names
        for position, (name, slug) in enumerate(
            technologies
        ):

            x = 30 + position * 165
            icon_y = y + 48

            svg.append(f'''
            <rect x="{x + 30}" y="{icon_y}"
                  width="64" height="64"
                  rx="10"
                  fill="{BACKGROUND}"
                  stroke="{BORDER}"/>
            ''')

            svg.append(
                render_icon(
                    name,
                    slug,
                    x + 40,
                    icon_y + 10
                )
            )

            svg.append(f'''
            <text x="{x + 62}" y="{y + 134}"
                  text-anchor="middle"
                  font-family="Arial, sans-serif"
                  font-size="13"
                  fill="{TEXT}">
              {escape(name)}
            </text>
            ''')

    svg.append("</svg>")

    output = ASSETS / "toolkit.svg"

    output.write_text(
        "\n".join(svg),
        encoding="utf-8"
    )

    print("\nToolkit generated successfully!")
    print(f"Output: {output}")


if __name__ == "__main__":
    generate_toolkit()
