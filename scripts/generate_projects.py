
from pathlib import Path
from xml.sax.saxutils import escape

# Project directory
ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "assets" / "projects"

OUTPUT.mkdir(parents=True, exist_ok=True)

# Neural Violet design system
COLORS = {
    "background": "#100d1c",
    "surface": "#221b36",
    "accent": "#a78bfa",
    "text": "#ede9fe",
    "secondary": "#b5acc8",
    "border": "#514366",
    "highlight": "#c4b5fd",
}

# Project information
PROJECTS = [
    {
        "filename": "neuroroute",
        "name": "NeuroRoute",
        "category": "ARTIFICIAL INTELLIGENCE",
        "description": [
            "Adaptive AI inference architecture",
            "with dynamic computational pathways."
        ],
        "stack": "Python | Groq API | Streamlit",
        "icon": "workflow",
    },
    {
        "filename": "machine-learning",
        "name": "Machine Learning Project",
        "category": "MACHINE LEARNING",
        "description": [
            "Exploring practical applications",
            "of machine learning techniques."
        ],
        "stack": "Machine Learning",
        "icon": "brain",
    },
    {
        "filename": "server-client-chat",
        "name": "Server-Client Chat",
        "category": "COMPUTER NETWORKS",
        "description": [
            "A communication system based",
            "on client-server architecture."
        ],
        "stack": "Networking | Client-Server",
        "icon": "network",
    },
    {
        "filename": "video-chat",
        "name": "Video Chat System",
        "category": "SOFTWARE DEVELOPMENT",
        "description": [
            "An application designed for",
            "video-based communication."
        ],
        "stack": "Application Development",
        "icon": "video",
    },
]

# Custom SVG icons
ICONS = {
    "workflow": """
        <rect x="14" y="0" width="22" height="16" rx="4"/>
        <rect x="0" y="34" width="20" height="16" rx="4"/>
        <rect x="30" y="34" width="20" height="16" rx="4"/>
        <path d="M25 16 V25 H10 V34
                 M25 25 H40 V34"/>
    """,

    "brain": """
        <path d="M25 8 C15 -4 2 8 8 19
                 C-3 25 2 40 13 39
                 C12 51 25 53 25 40
                 C25 53 38 51 37 39
                 C48 40 53 25 42 19
                 C48 8 35 -4 25 8 Z"/>
        <path d="M25 8 V40
                 M8 19 L17 24
                 M42 19 L33 24
                 M13 39 L18 32
                 M37 39 L32 32"/>
    """,

    "network": """
        <circle cx="25" cy="8" r="7"/>
        <circle cx="8" cy="42" r="7"/>
        <circle cx="42" cy="42" r="7"/>
        <path d="M21 15 L12 35
                 M29 15 L38 35
                 M15 42 H35"/>
    """,

    "video": """
        <rect x="0" y="10" width="32"
              height="30" rx="5"/>
        <path d="M32 20 L50 10
                 V40 L32 30 Z"/>
    """,
}


def generate_card(project):
    """Generate an individual project SVG card."""

    name = escape(project["name"])
    category = escape(project["category"])
    line1 = escape(project["description"][0])
    line2 = escape(project["description"][1])
    stack = escape(project["stack"])

    icon = ICONS[project["icon"]]

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg"
        width="440" height="230"
        viewBox="0 0 440 230">

        <title>{name}</title>

        <defs>
            <linearGradient id="bg"
                x1="0%" y1="0%"
                x2="100%" y2="100%">

                <stop offset="0%"
                    stop-color="{COLORS["surface"]}"/>

                <stop offset="100%"
                    stop-color="{COLORS["background"]}"/>

            </linearGradient>
        </defs>

        <!-- Card background -->
        <rect x="1" y="1"
            width="438" height="228"
            rx="12"
            fill="url(#bg)"
            stroke="{COLORS["border"]}"/>

        <!-- Category -->
        <circle cx="22" cy="24" r="3"
            fill="{COLORS["accent"]}"/>

        <text x="34" y="28"
            font-family="monospace"
            font-size="10"
            letter-spacing="1"
            fill="{COLORS["accent"]}">
            {category}
        </text>

        <!-- Project title -->
        <text x="20" y="76"
            font-family="Arial, sans-serif"
            font-size="24"
            font-weight="bold"
            fill="{COLORS["text"]}">
            {name}
        </text>

        <!-- Custom icon -->
        <g transform="translate(365 18) scale(0.9)"
            stroke="{COLORS["accent"]}"
            stroke-width="2"
            stroke-linejoin="round"
            stroke-linecap="round"
            fill="none">
            {icon}
        </g>

        <!-- Description -->
        <g font-family="Arial, sans-serif"
            font-size="14"
            fill="{COLORS["secondary"]}">

            <text x="20" y="110">{line1}</text>
            <text x="20" y="132">{line2}</text>

        </g>

        <!-- Divider -->
        <path d="M20 153 H420"
            stroke="{COLORS["border"]}"/>

        <!-- Technology or domain -->
        <text x="20" y="179"
            font-family="monospace"
            font-size="11"
            fill="{COLORS["highlight"]}">
            {stack}
        </text>

        <!-- Link indicator -->
        <text x="420" y="210"
            text-anchor="end"
            font-family="monospace"
            font-size="11"
            fill="{COLORS["accent"]}">
            VIEW PROJECT &#8599;
        </text>

    </svg>'''

    file_path = OUTPUT / f'{project["filename"]}.svg'

    file_path.write_text(svg, encoding="utf-8")

    print(f"Generated: {file_path.name}")


# Generate all secondary project cards
if __name__ == "__main__":

    print("\nGenerating Neural Violet project cards...\n")

    for project in PROJECTS:
        generate_card(project)

    print("\nAll project cards generated successfully!")
