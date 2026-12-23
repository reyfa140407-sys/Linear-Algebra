"""
LinAlg Studio — Interactive Linear Algebra Web Application
Theme: Royal Maroon & Antique Gold
Built with Python, Streamlit, NumPy, Plotly, and Pillow.

Team:
- Enjel Monalisa Liberti   (SID: 004202500090)
- Muhammad Akram Mansur    (SID: 004202500140)
- Tongam Partahi Simamora  (SID: 004202500043)
"""
from __future__ import annotations

import io
import math
from pathlib import Path

import numpy as np
import plotly.graph_objects as go
import streamlit as st
from PIL import Image, ImageDraw, ImageOps

st.set_page_config(
    page_title="LinAlg Studio | Linear Algebra App",
    page_icon="👑",
    layout="wide",
    initial_sidebar_state="expanded",
)

ROOT_DIR = Path(__file__).resolve().parent

# Royal Maroon & Antique Gold Palette
MAROON = "#7b1e32"
DEEP_MAROON = "#521120"
GOLD = "#c4962c"
BRIGHT_GOLD = "#d9b04c"
ROSE_WINE = "#9f3b54"
BRONZE = "#9c6b21"
WARM_SLATE = "#8a7e72"
EPS = 1e-9

MENU_TEAM = "1. Team Profile"
MENU_VECTORS = "2. Vector Operations (2D & 3D)"
MENU_TRANSFORMS = "3. Image Transformations"
MENU_ITEMS = [
    (MENU_TEAM, "👥"),
    (MENU_VECTORS, "📊"),
    (MENU_TRANSFORMS, "🖼️"),
]

TEAM_ROSTER = [
    {
        "full_name": "Enjel Monalisa Liberti",
        "sid": "004202500090",
        "tag": "Member 01",
        "monogram": "EL",
        "frame_color": "#d4af55",  # champagne gold
        "tint_bg": "#fcf6e6",
        "ink": "#6e5010",
        "candidates": [
            "member1.jpg",
            "member1.jpeg",
            "member1.png",
            "member1.webp",
            "member1.jpg.jpeg",
            "enjel.jpg",
            "enjel.jpeg",
            "enjel.png",
            "enjel.webp",
        ],
    },
    {
        "full_name": "Muhammad Akram Mansur",
        "sid": "004202500140",
        "tag": "Member 02",
        "monogram": "MM",
        "frame_color": "#8f2c42",  # royal maroon
        "tint_bg": "#f9ecef",
        "ink": "#5c1323",
        "candidates": [
            "member2.jpg",
            "member2.jpeg",
            "member2.png",
            "member2.webp",
            "member2.jpg.jpeg",
            "akram.jpg",
            "akram.jpeg",
            "akram.png",
            "akram.webp",
        ],
    },
    {
        "full_name": "Tongam Partahi Simamora",
        "sid": "004202500043",
        "tag": "Member 03",
        "monogram": "TS",
        "frame_color": "#c59142",  # antique bronze gold
        "tint_bg": "#faf1e2",
        "ink": "#694613",
        "candidates": [
            "member3.jpg",
            "member3.jpeg",
            "member3.png",
            "member3.webp",
            "member3.jpg.jpeg",
            "tongam.jpg",
            "tongam.jpeg",
            "tongam.png",
            "tongam.webp",
        ],
    },
]


# =====================================================================
# Theme Styling (Royal Maroon, Antique Gold & Pill Sidebar Menu)
# =====================================================================
def inject_studio_theme() -> None:
    st.markdown(
        """
<style>
.stApp {
    background: linear-gradient(155deg, #fdfaf4 0%, #f8f1e5 52%, #f4e6e8 100%);
    color: #2d181c;
}
[data-testid="stHeader"] {
    background: transparent;
}
.stApp h1, .stApp h2, .stApp h3, .stApp p, .stApp label,
[data-testid="stMarkdownContainer"],
[data-testid="stMetricValue"],
[data-testid="stMetricLabel"] {
    color: #2d181c;
}
.block-container {
    padding-top: 2rem;
    padding-bottom: 2.5rem;
    max-width: 1200px;
}

/* Sidebar Shell */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #faf4e8 0%, #f5eceb 100%);
    border-right: 1.5px solid #e2cc98;
}
.sidebar-brand {
    font-size: 1.3rem;
    font-weight: 800;
    color: #5c1323 !important;
    letter-spacing: -0.2px;
    margin-bottom: 2px;
}
.sidebar-caption {
    font-size: 0.78rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.9px;
    color: #9b7320 !important;
    padding-bottom: 14px;
    margin-bottom: 16px;
    border-bottom: 1.5px solid #e2cc98;
}
.sidebar-menu-label {
    font-size: 0.75rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 1px;
    color: #82611b !important;
    margin-bottom: 8px;
}
.sidebar-footer {
    margin-top: 26px;
    padding-top: 14px;
    border-top: 1px solid #e2cc98;
    font-size: 0.78rem;
    color: #7a5c5e !important;
    line-height: 1.5;
}

/* Pill Navigation Buttons in Sidebar */
[data-testid="stSidebar"] .stButton {
    margin-bottom: 0.35rem;
}
[data-testid="stSidebar"] .stButton > button {
    border-radius: 18px !important;
    padding: 0.72rem 1.35rem !important;
    font-size: 0.96rem !important;
    font-weight: 600 !important;
    line-height: 1.3 !important;
    text-align: left !important;
    background: #ffffff !important;
    border: 1.5px solid #e5d6b7 !important;
    box-shadow: 0 2px 8px rgba(82, 17, 32, 0.05) !important;
    transition: all 0.18s ease !important;
}
[data-testid="stSidebar"] .stButton > button,
[data-testid="stSidebar"] .stButton > button div,
[data-testid="stSidebar"] .stButton > button p,
[data-testid="stSidebar"] .stButton > button span {
    color: #2d181c !important;
}
[data-testid="stSidebar"] .stButton > button:hover {
    background: #fcf1d8 !important;
    border: 1.5px solid #d4af55 !important;
    box-shadow: 0 4px 12px rgba(196, 150, 44, 0.18) !important;
    transform: translateX(2px);
}
[data-testid="stSidebar"] .stButton > button:hover,
[data-testid="stSidebar"] .stButton > button:hover div,
[data-testid="stSidebar"] .stButton > button:hover p,
[data-testid="stSidebar"] .stButton > button:hover span {
    color: #5c1323 !important;
}
[data-testid="stSidebar"] .stButton > button[kind="primary"],
[data-testid="stSidebar"] .stButton > button[data-testid="stBaseButton-primary"] {
    background: linear-gradient(135deg, #6d1a2c 0%, #8f243b 100%) !important;
    border: 1.5px solid #d4af55 !important;
    font-weight: 700 !important;
    box-shadow: 0 6px 16px rgba(109, 26, 44, 0.28) !important;
}
[data-testid="stSidebar"] .stButton > button[kind="primary"],
[data-testid="stSidebar"] .stButton > button[kind="primary"] div,
[data-testid="stSidebar"] .stButton > button[kind="primary"] p,
[data-testid="stSidebar"] .stButton > button[kind="primary"] span,
[data-testid="stSidebar"] .stButton > button[data-testid="stBaseButton-primary"],
[data-testid="stSidebar"] .stButton > button[data-testid="stBaseButton-primary"] div,
[data-testid="stSidebar"] .stButton > button[data-testid="stBaseButton-primary"] p,
[data-testid="stSidebar"] .stButton > button[data-testid="stBaseButton-primary"] span {
    color: #fffaf0 !important;
}
[data-testid="stSidebar"] .stButton > button[kind="primary"]:hover,
[data-testid="stSidebar"] .stButton > button[data-testid="stBaseButton-primary"]:hover {
    background: linear-gradient(135deg, #541120 0%, #731c2f 100%) !important;
    border-color: #e6c66f !important;
}

/* Main Content Cards & Typography */
.hero-panel {
    background: linear-gradient(135deg, #521120 0%, #7b1e32 58%, #470d1a 100%);
    border: 2px solid #cda03f;
    border-radius: 24px;
    padding: 36px 34px;
    box-shadow: 0 12px 30px rgba(82, 17, 32, 0.22);
    height: 100%;
}
.hero-panel .eyebrow-chip {
    display: inline-block;
    background: rgba(217, 176, 76, 0.18);
    color: #f7de9c !important;
    border: 1px solid #d9b04c;
    border-radius: 999px;
    font-size: 0.76rem;
    font-weight: 700;
    letter-spacing: 1.1px;
    text-transform: uppercase;
    padding: 5px 14px;
    margin-bottom: 14px;
}
.hero-panel .hero-heading {
    font-size: 2.2rem;
    font-weight: 800;
    color: #fffaf0 !important;
    line-height: 1.18;
    margin: 0 0 14px 0;
}
.hero-panel .hero-copy {
    font-size: 1rem;
    color: #f4e4d6 !important;
    line-height: 1.65;
    margin: 0;
}
.snapshot-card {
    background: rgba(255, 252, 246, 0.95);
    border: 1.5px solid #e1cb96;
    border-radius: 24px;
    padding: 26px 26px 22px 26px;
    box-shadow: 0 10px 24px rgba(82, 17, 32, 0.08);
    height: 100%;
}
.snapshot-heading {
    font-size: 0.78rem;
    text-transform: uppercase;
    letter-spacing: 1.2px;
    font-weight: 750;
    color: #8f6b20 !important;
    margin-bottom: 14px;
}
.snapshot-item {
    background: #f9eff1;
    border-left: 4px solid #7b1e32;
    border-radius: 12px;
    padding: 12px 15px;
    margin-bottom: 11px;
}
.snapshot-item.alt {
    background: #fcf5e5;
    border-left-color: #c4962c;
}
.snapshot-title {
    font-weight: 700;
    font-size: 0.98rem;
    color: #3d141d !important;
    margin-bottom: 2px;
}
.snapshot-desc {
    font-size: 0.86rem;
    color: #63494f !important;
    margin: 0;
    line-height: 1.45;
}
.stat-strip {
    display: flex;
    gap: 10px;
    margin-top: 14px;
}
.stat-pill {
    flex: 1;
    background: linear-gradient(180deg, #fdf8ec 0%, #f6ead0 100%);
    border: 1px solid #dec27f;
    border-radius: 12px;
    padding: 9px 8px;
    text-align: center;
}
.stat-num {
    font-weight: 800;
    font-size: 1.08rem;
    color: #6d1a2c !important;
}
.stat-lbl {
    font-size: 0.71rem;
    color: #82611b !important;
    text-transform: uppercase;
    letter-spacing: 0.5px;
    font-weight: 600;
}
.section-bar {
    font-size: 1.28rem;
    font-weight: 800;
    color: #5c1323 !important;
    margin: 28px 0 14px 0;
    padding-left: 12px;
    border-left: 4px solid #c4962c;
}
.team-card {
    background: rgba(255, 252, 246, 0.96);
    border: 2px solid #d9be82;
    border-radius: 20px;
    padding: 16px 18px 18px 18px;
    box-shadow: 0 8px 22px rgba(82, 17, 32, 0.08);
    margin-top: 6px;
    margin-bottom: 12px;
}
.portrait-mat {
    border-radius: 16px;
    padding: 8px;
    margin-bottom: 4px;
    box-shadow: inset 0 0 0 1px rgba(255, 255, 255, 0.45);
}
.portrait-fallback {
    width: 100%;
    height: 240px;
    border-radius: 11px;
    border: 3px solid #fffaf0;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 3.1rem;
    font-weight: 800;
    letter-spacing: 1.5px;
}
.member-tag {
    display: inline-block;
    font-size: 0.72rem;
    font-weight: 700;
    letter-spacing: 0.8px;
    text-transform: uppercase;
    padding: 3px 11px;
    border-radius: 999px;
    margin-bottom: 8px;
}
.member-fullname {
    font-size: 1.12rem;
    font-weight: 750;
    color: #3a121b !important;
    line-height: 1.3;
    margin: 0 0 4px 0;
}
.member-sid {
    font-size: 0.88rem;
    color: #7c5c20 !important;
    font-weight: 650;
    letter-spacing: 0.35px;
    margin: 0;
}
.status-badge {
    display: inline-block;
    font-size: 0.8rem;
    font-weight: 700;
    padding: 4px 12px;
    border-radius: 999px;
    margin-top: 6px;
    border: 1px solid rgba(196, 150, 44, 0.35);
}
.footer-note {
    text-align: center;
    color: #7a5c5e !important;
    font-size: 0.82rem;
    font-weight: 500;
    padding-top: 18px;
    margin-top: 28px;
    border-top: 1.5px solid #e0ca96;
}

/* Main Area Buttons */
section.main .stButton > button,
[data-testid="stAppViewContainer"] .stMain .stButton > button {
    border-radius: 12px !important;
    font-weight: 650 !important;
    padding: 0.48rem 1.1rem !important;
    border: 1.5px solid #d7bc7b !important;
    background: #fffdf8 !important;
    color: #5c1323 !important;
    transition: all 0.18s ease !important;
}
section.main .stButton > button:hover,
[data-testid="stAppViewContainer"] .stMain .stButton > button:hover {
    background: #faf0d7 !important;
    border-color: #b88b28 !important;
    color: #460c18 !important;
}
section.main .stButton > button[kind="primary"],
section.main .stButton > button[data-testid="stBaseButton-primary"],
[data-testid="stAppViewContainer"] .stMain .stButton > button[kind="primary"],
[data-testid="stAppViewContainer"] .stMain .stButton > button[data-testid="stBaseButton-primary"] {
    background: linear-gradient(135deg, #6d1a2c 0%, #8c243a 100%) !important;
    border: 1.5px solid #d4af55 !important;
    color: #fffaf0 !important;
}
section.main .stButton > button[kind="primary"] p,
section.main .stButton > button[data-testid="stBaseButton-primary"] p,
[data-testid="stAppViewContainer"] .stMain .stButton > button[kind="primary"] p,
[data-testid="stAppViewContainer"] .stMain .stButton > button[data-testid="stBaseButton-primary"] p {
    color: #fffaf0 !important;
}
.stDownloadButton > button {
    border-radius: 12px !important;
    font-weight: 650 !important;
    background: linear-gradient(135deg, #c4962c 0%, #dab24f 100%) !important;
    border: 1.5px solid #9f751a !important;
    color: #361018 !important;
}
.stDownloadButton > button:hover {
    background: linear-gradient(135deg, #b08420 0%, #cca23d 100%) !important;
    color: #290b11 !important;
}
</style>
""",
        unsafe_allow_html=True,
    )


def switch_view(target: str) -> None:
    st.session_state["active_view"] = target


def render_sidebar_nav() -> str:
    with st.sidebar:
        st.markdown(
            '<div class="sidebar-brand">👑 LinAlg Studio</div>'
            '<div class="sidebar-caption">Linear Algebra Final Project</div>',
            unsafe_allow_html=True,
        )
        st.markdown('<div class="sidebar-menu-label">Menu</div>', unsafe_allow_html=True)
        active = st.session_state["active_view"]
        for idx, (view_name, icon) in enumerate(MENU_ITEMS):
            is_current = active == view_name
            st.button(
                f"{icon} {view_name}",
                key=f"sidebar_nav_{idx}",
                type="primary" if is_current else "secondary",
                on_click=switch_view,
                args=(view_name,),
            )
        st.markdown(
            '<div class="sidebar-footer">'
            'Built with Python, Streamlit,<br/>NumPy, Plotly & Pillow.'
            '</div>',
            unsafe_allow_html=True,
        )
    return st.session_state["active_view"]


# =====================================================================
# Shared Utilities: Photos & LaTeX Formatting
# =====================================================================
def _hex_to_rgb(h: str) -> tuple[int, int, int]:
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def _list_repo_files() -> list[Path]:
    if not ROOT_DIR.exists():
        return []
    return sorted(
        p for p in ROOT_DIR.rglob("*")
        if p.is_file() and not any(part in {".git", "__pycache__"} for part in p.parts)
    )


def _load_framed_photo(
    member: dict, idx: int, all_files: list[Path], size: tuple[int, int] = (320, 360)
):
    ignored_ext = {
        ".py", ".txt", ".md", ".html", ".htm", ".json", ".toml", ".yml", ".yaml", ".csv"
    }
    image_candidates = [p for p in all_files if p.suffix.lower() not in ignored_ext]

    wanted_exact = {c.lower() for c in member["candidates"]}
    matched = [p for p in image_candidates if p.name.lower() in wanted_exact]

    if not matched:
        name_parts = [w.lower() for w in member["full_name"].split() if len(w) >= 3]
        keywords = [
            f"member{idx}", f"member {idx}", f"member_{idx}", f"member-{idx}"
        ] + name_parts
        matched = [
            p for p in image_candidates
            if any(k in p.name.lower() for k in keywords)
        ]

    if not matched:
        return None, "Belum ketemu file foto yang cocok"

    errors = []
    for path in matched:
        try:
            with Image.open(path) as raw:
                rgba = ImageOps.exif_transpose(raw).convert("RGBA")
                bg = Image.new("RGBA", rgba.size, (255, 255, 255, 255))
                bg.alpha_composite(rgba)
                photo = ImageOps.fit(
                    bg.convert("RGB"),
                    size,
                    method=Image.Resampling.LANCZOS,
                    centering=(0.5, 0.22),
                )

            pad = 12
            inner_pad = 4
            fw = size[0] + 2 * (pad + inner_pad)
            fh = size[1] + 2 * (pad + inner_pad)
            canvas = Image.new("RGB", (fw, fh), _hex_to_rgb(member["frame_color"]))
            draw = ImageDraw.Draw(canvas)
            draw.rectangle(
                [pad, pad, fw - pad - 1, fh - pad - 1],
                fill=(255, 250, 240),
            )
            canvas.paste(photo, (pad + inner_pad, pad + inner_pad))
            return canvas, f"OK -> {path.relative_to(ROOT_DIR).as_posix()}"
        except Exception as err:
            errors.append(f"{path.name}: {type(err).__name__} ({err})")

    return None, " | ".join(errors)


def fmt_scalar(value: float) -> str:
    val = float(value)
    if abs(val) < 1e-12:
        val = 0.0
    return f"{val:.4g}"


def fmt_vec_latex(vec: np.ndarray) -> str:
    entries = r"\\".join(fmt_scalar(c) for c in vec)
    return r"\begin{bmatrix}" + entries + r"\end{bmatrix}"


def fmt_mat_latex(mat: np.ndarray) -> str:
    rows = [" & ".join(fmt_scalar(c) for c in row) for row in mat]
    return r"\begin{bmatrix}" + r"\\".join(rows) + r"\end{bmatrix}"


# =====================================================================
# Shared Plotting Engine (Plotly 2D & 3D)
# =====================================================================
def make_vector_trace(
    label: str, tip, color: str, tail=None, dash: str = "solid", width: int = 3
) -> dict:
    tip_arr = np.asarray(tip, dtype=float)
    tail_arr = np.zeros_like(tip_arr) if tail is None else np.asarray(tail, dtype=float)
    return dict(
        label=label, tail=tail_arr, tip=tip_arr, color=color, dash=dash, width=width
    )


def hex_to_rgba(hex_color: str, alpha: float) -> str:
    h = hex_color.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return f"rgba({r},{g},{b},{alpha})"


def compute_axis_bound(vectors, polygons, arcs) -> float:
    coords = []
    for vec in vectors:
        coords.extend([vec["tail"], vec["tip"]])
    for poly_pts, _, _ in polygons:
        coords.extend(list(poly_pts))
    for arc_pts, _, _, _ in arcs:
        coords.extend(list(arc_pts))
    peak = max((float(np.max(np.abs(pt))) for pt in coords), default=1.0)
    return max(peak, 1.5) * 1.25


def sample_angle_arc(u: np.ndarray, v: np.ndarray, radius: float, steps: int = 44):
    nu, nv = np.linalg.norm(u), np.linalg.norm(v)
    if nu < EPS or nv < EPS:
        return None
    eu, ev = u / nu, v / nv
    theta = math.acos(float(np.clip(eu @ ev, -1.0, 1.0)))
    if theta < 1e-6 or abs(theta - math.pi) < 1e-6:
        return None
    pts = [
        (math.sin((1 - s) * theta) * eu + math.sin(s * theta) * ev) / math.sin(theta)
        for s in np.linspace(0, 1, steps)
    ]
    return radius * np.array(pts)


def build_2d_figure(vectors, polygons=(), arcs=()) -> go.Figure:
    bound = compute_axis_bound(vectors, polygons, arcs)
    fig = go.Figure()
    for pts, label, color in polygons:
        closed = np.vstack([pts, pts[:1]])
        fig.add_trace(
            go.Scatter(
                x=closed[:, 0],
                y=closed[:, 1],
                mode="lines",
                fill="toself",
                fillcolor=hex_to_rgba(color, 0.16),
                line=dict(color=color, width=1.4, dash="dot"),
                name=label,
                hoverinfo="skip",
            )
        )
    for pts, label, color, dash in arcs:
        fig.add_trace(
            go.Scatter(
                x=pts[:, 0],
                y=pts[:, 1],
                mode="lines",
                line=dict(color=color, width=2.2, dash=dash),
                name=label,
                hoverinfo="skip",
            )
        )
    for vec in vectors:
        tail, tip = vec["tail"], vec["tip"]
        fig.add_trace(
            go.Scatter(
                x=[tail[0], tip[0]],
                y=[tail[1], tip[1]],
                mode="lines",
                line=dict(color=vec["color"], width=vec["width"], dash=vec["dash"]),
                name=vec["label"],
                hovertemplate=(
                    f"{vec['label']}<br>({tip[0]:.3g}, {tip[1]:.3g})<extra></extra>"
                ),
            )
        )
        if np.linalg.norm(tip - tail) > EPS:
            fig.add_annotation(
                x=tip[0],
                y=tip[1],
                ax=tail[0],
                ay=tail[1],
                xref="x",
                yref="y",
                axref="x",
                ayref="y",
                text="",
                showarrow=True,
                arrowhead=3,
                arrowsize=1.25,
                arrowwidth=max(vec["width"] - 0.5, 1.8),
                arrowcolor=vec["color"],
            )
    fig.update_layout(
        height=500,
        margin=dict(l=12, r=12, t=12, b=16),
        plot_bgcolor="#fdfaf4",
        paper_bgcolor="#fdfaf4",
        font=dict(color="#2d181c"),
        xaxis=dict(
            range=[-bound, bound],
            title="x",
            gridcolor="#eadfc9",
            zeroline=True,
            zerolinecolor="#6d4d53",
            zerolinewidth=1.5,
        ),
        yaxis=dict(
            range=[-bound, bound],
            title="y",
            gridcolor="#eadfc9",
            scaleanchor="x",
            scaleratio=1,
            zeroline=True,
            zerolinecolor="#6d4d53",
            zerolinewidth=1.5,
        ),
        legend=dict(orientation="h", yanchor="top", y=-0.12, x=0),
    )
    return fig


def build_3d_figure(vectors, polygons=(), arcs=()) -> go.Figure:
    bound = compute_axis_bound(vectors, polygons, arcs)
    fig = go.Figure()
    for pts, label, color in polygons:
        count = len(pts)
        fig.add_trace(
            go.Mesh3d(
                x=pts[:, 0],
                y=pts[:, 1],
                z=pts[:, 2],
                i=[0] * (count - 2),
                j=list(range(1, count - 1)),
                k=list(range(2, count)),
                color=color,
                opacity=0.22,
                name=label,
                showlegend=True,
                hoverinfo="skip",
            )
        )
        closed = np.vstack([pts, pts[:1]])
        fig.add_trace(
            go.Scatter3d(
                x=closed[:, 0],
                y=closed[:, 1],
                z=closed[:, 2],
                mode="lines",
                line=dict(color=color, width=2, dash="dot"),
                showlegend=False,
                hoverinfo="skip",
            )
        )
    for pts, label, color, dash in arcs:
        fig.add_trace(
            go.Scatter3d(
                x=pts[:, 0],
                y=pts[:, 1],
                z=pts[:, 2],
                mode="lines",
                line=dict(color=color, width=4, dash=dash),
                name=label,
                hoverinfo="skip",
            )
        )
    for vec in vectors:
        tail, tip = vec["tail"], vec["tip"]
        fig.add_trace(
            go.Scatter3d(
                x=[tail[0], tip[0]],
                y=[tail[1], tip[1]],
                z=[tail[2], tip[2]],
                mode="lines",
                line=dict(
                    color=vec["color"], width=max(vec["width"] + 3, 5), dash=vec["dash"]
                ),
                name=vec["label"],
                hovertemplate=(
                    f"{vec['label']}<br>({tip[0]:.3g}, {tip[1]:.3g}, {tip[2]:.3g})"
                    "<extra></extra>"
                ),
            )
        )
        delta = tip - tail
        length = np.linalg.norm(delta)
        if length > EPS:
            unit = delta / length
            fig.add_trace(
                go.Cone(
                    x=[tip[0]],
                    y=[tip[1]],
                    z=[tip[2]],
                    u=[unit[0]],
                    v=[unit[1]],
                    w=[unit[2]],
                    anchor="tip",
                    sizemode="absolute",
                    sizeref=bound * 0.11,
                    showscale=False,
                    colorscale=[[0, vec["color"]], [1, vec["color"]]],
                    showlegend=False,
                    hoverinfo="skip",
                )
            )
    axis_cfg = dict(
        range=[-bound, bound],
        showbackground=True,
        backgroundcolor="#faf4e8",
        gridcolor="#e3d3b5",
        zerolinecolor="#6d4d53",
    )
    fig.update_layout(
        height=540,
        margin=dict(l=0, r=0, t=0, b=0),
        paper_bgcolor="#fdfaf4",
        font=dict(color="#2d181c"),
        scene=dict(
            xaxis=dict(title="x", **axis_cfg),
            yaxis=dict(title="y", **axis_cfg),
            zaxis=dict(title="z", **axis_cfg),
            aspectmode="cube",
        ),
        legend=dict(orientation="h", yanchor="top", y=-0.02, x=0),
    )
    return fig


# =====================================================================
# MENU 1: Team Profile
# =====================================================================
def render_team_profile() -> None:
    hero_col, snap_col = st.columns([1.32, 1], gap="large")
    with hero_col:
        st.markdown(
            '<div class="hero-panel">'
            '<div class="eyebrow-chip">Final Project • Python & Streamlit</div>'
            '<div class="hero-heading">Explore Vectors & Matrix Transformations Visually</div>'
            '<p class="hero-copy">'
            'LinAlg Studio turns core Linear Algebra concepts into an interactive '
            'sandbox. Compute step-by-step vector operations in 2D and 3D space, '
            'or deform any uploaded image using 3×3 homogeneous transformation matrices '
            'with real-time determinants and inverse verification.'
            '</p>'
            '</div>',
            unsafe_allow_html=True,
        )
        st.markdown('<div style="height:10px;"></div>', unsafe_allow_html=True)
        btn_a, btn_b, _ = st.columns([1.15, 1.15, 0.7])
        with btn_a:
            st.button(
                "📊 Open Vector Operations",
                type="primary",
                on_click=switch_view,
                args=(MENU_VECTORS,),
                key="hero_vec_btn",
            )
        with btn_b:
            st.button(
                "🖼️ Open Transformations",
                on_click=switch_view,
                args=(MENU_TRANSFORMS,),
                key="hero_mat_btn",
            )

    with snap_col:
        st.markdown(
            '<div class="snapshot-card">'
            '<div class="snapshot-heading">Inside This Workspace</div>'
            '<div class="snapshot-item">'
            '<div class="snapshot-title">📊 Vector Operations (2D & 3D)</div>'
            '<p class="snapshot-desc">Addition, subtraction, scalar scaling, dot & cross product, magnitude, angle, and orthogonal projection with basis toggles.</p>'
            '</div>'
            '<div class="snapshot-item alt">'
            '<div class="snapshot-title">🖼️ Image Transformations</div>'
            '<p class="snapshot-desc">Rotation, scaling, reflection, shearing, and translation with symbolic & numeric matrices, inverse M⁻¹, and PNG/JPEG export.</p>'
            '</div>'
            '<div class="stat-strip">'
            '<div class="stat-pill"><div class="stat-num">8</div><div class="stat-lbl">Vector Ops</div></div>'
            '<div class="stat-pill"><div class="stat-num">5</div><div class="stat-lbl">Matrix Warps</div></div>'
            '<div class="stat-pill"><div class="stat-num">3</div><div class="stat-lbl">Members</div></div>'
            '</div>'
            '</div>',
            unsafe_allow_html=True,
        )

    st.markdown('<div class="section-bar">Meet the Project Team</div>', unsafe_allow_html=True)
    all_files = _list_repo_files()
    cols = st.columns(3, gap="medium")
    debug_lines = []

    for idx, (col, member) in enumerate(zip(cols, TEAM_ROSTER), start=1):
        framed_img, status = _load_framed_photo(member, idx, all_files)
        debug_lines.append(f"- **{member['full_name']}**: `{status}`")
        with col:
            if framed_img is not None:
                st.image(framed_img)
            else:
                st.markdown(
                    f'<div class="portrait-mat" style="background:{member["frame_color"]};">'
                    f'<div class="portrait-fallback" style="background:{member["tint_bg"]};color:{member["ink"]};">'
                    f'{member["monogram"]}'
                    f'</div></div>',
                    unsafe_allow_html=True,
                )
            st.markdown(
                f'<div class="team-card" style="border-color:{member["frame_color"]};">'
                f'<div class="member-tag" style="background:{member["tint_bg"]};color:{member["ink"]};border:1px solid {member["frame_color"]};">{member["tag"]}</div>'
                f'<div class="member-fullname">{member["full_name"]}</div>'
                f'<div class="member-sid">SID: {member["sid"]}</div>'
                f'</div>',
                unsafe_allow_html=True,
            )

    with st.expander("🔍 Cek File Foto (hapus blok ini kalau udah beres)"):
        st.markdown("**Status tiap anggota:**")
        st.markdown("\n".join(debug_lines))
        file_list = [p.relative_to(ROOT_DIR).as_posix() for p in all_files]
        st.markdown("**Daftar file di repo GitHub:**")
        st.code("\n".join(file_list) if file_list else "(kosong)")


# =====================================================================
# MENU 2: Vector Operations (2D & 3D)
# =====================================================================
OP_ADD = "Addition (u + v)"
OP_SUB = "Subtraction (u − v)"
OP_SCALE = "Scalar Scaling (c · u)"
OP_DOT = "Dot Product (u · v)"
OP_CROSS = "Cross Product (u × v) — 3D"
OP_NORM = "Magnitude & Unit Vector (‖u‖)"
OP_ANGLE = "Angle Between Vectors (θ)"
OP_PROJ = "Projection (proj_v u)"

VECTOR_OPS = [OP_ADD, OP_SUB, OP_SCALE, OP_DOT, OP_CROSS, OP_NORM, OP_ANGLE, OP_PROJ]
NEEDS_SECOND_VECTOR = {OP_ADD, OP_SUB, OP_DOT, OP_CROSS, OP_ANGLE, OP_PROJ}


def input_vector_row(label: str, dim: int, defaults: list[float]) -> np.ndarray:
    st.markdown(f"**Vector {label}**")
    axes = ["x", "y", "z"]
    cols = st.columns(dim)
    values = [
        cols[i].number_input(
            f"{label}_{axes[i]}",
            value=float(defaults[i]),
            step=0.5,
            key=f"vec_input_{label}_{i}",
        )
        for i in range(dim)
    ]
    return np.array(values, dtype=float)


def render_vector_operations() -> None:
    st.markdown("### 📊 Vector Operations (2D & 3D)")
    st.caption(
        "Configure coordinates, toggle standard basis vectors, and inspect exact LaTeX derivations alongside the live plot."
    )

    ctrl1, ctrl2, ctrl3 = st.columns([2, 1.1, 1.1])
    with ctrl1:
        operation = st.selectbox("Select Operation", VECTOR_OPS)
    two_vecs = operation in NEEDS_SECOND_VECTOR

    with ctrl2:
        if operation == OP_CROSS:
            dim = 3
            st.markdown("**Dimension**")
            st.caption("Locked to 3D (ℝ³) for cross product.")
        else:
            dim_choice = st.radio(
                "Dimension", ["2D Space", "3D Space"], horizontal=True
            )
            dim = 3 if dim_choice == "3D Space" else 2
    with ctrl3:
        st.markdown("**Canvas Aids**")
        show_basis = st.checkbox("Show basis (î, ĵ, k̂)", value=True)

    in_left, in_right = st.columns(2, gap="large")
    with in_left:
        u = input_vector_row("u", dim, [3.0, 1.5, 1.0])
    with in_right:
        if two_vecs:
            v = input_vector_row("v", dim, [1.0, 3.5, 2.0])
            c_val = None
        elif operation == OP_SCALE:
            v = None
            st.markdown("**Scalar Multiplier**")
            c_val = st.number_input("Scalar c", value=2.0, step=0.5)
        else:
            v = None
            c_val = None
            st.info("Single-vector operation: adjust components of vector **u** on the left.")

    st.divider()

    plot_col, calc_col = st.columns([1.42, 1.05], gap="large")
    vectors: list[dict] = []
    polygons: list[tuple] = []
    arcs: list[tuple] = []

    if show_basis:
        basis_defs = [("î", [1, 0, 0], WARM_SLATE), ("ĵ", [0, 1, 0], WARM_SLATE)]
        if dim == 3:
            basis_defs.append(("k̂", [0, 0, 1], WARM_SLATE))
        for b_label, b_raw, b_col in basis_defs:
            vectors.append(
                make_vector_trace(
                    b_label, b_raw[:dim], b_col, dash="dot", width=2
                )
            )

    with calc_col:
        st.subheader("Step-by-Step Solution")
        warning_text = None

        if operation == OP_ADD:
            res = u + v
            st.latex(
                r"\mathbf{u}+\mathbf{v}="
                + fmt_vec_latex(u)
                + "+"
                + fmt_vec_latex(v)
                + "="
                + fmt_vec_latex(res)
            )
            m1, m2 = st.columns(2)
            m1.metric("‖u + v‖", fmt_scalar(np.linalg.norm(res)))
            m2.metric("‖u‖ + ‖v‖", fmt_scalar(np.linalg.norm(u) + np.linalg.norm(v)))
            st.caption(
                "Parallelogram rule: adding tip-to-tail produces the main diagonal."
            )
            vectors.extend(
                [
                    make_vector_trace("u", u, MAROON),
                    make_vector_trace("v", v, GOLD),
                    make_vector_trace("v (shifted)", v, GOLD, tail=u, dash="dash", width=2),
                    make_vector_trace("u (shifted)", u, MAROON, tail=v, dash="dash", width=2),
                    make_vector_trace("u + v", res, DEEP_MAROON, width=4),
                ]
            )
            polygons.append(
                (np.array([np.zeros(dim), u, res, v]), "Parallelogram Span", GOLD)
            )

        elif operation == OP_SUB:
            res = u - v
            st.latex(
                r"\mathbf{u}-\mathbf{v}="
                + fmt_vec_latex(u)
                + "-"
                + fmt_vec_latex(v)
                + "="
                + fmt_vec_latex(res)
            )
            st.metric("Distance ‖u − v‖", fmt_scalar(np.linalg.norm(res)))
            st.caption(
                "Geometrically, u − v points directly from the tip of v to the tip of u."
            )
            vectors.extend(
                [
                    make_vector_trace("u", u, MAROON),
                    make_vector_trace("v", v, GOLD),
                    make_vector_trace("u − v (origin)", res, BRONZE, width=4),
                    make_vector_trace("u − v (v → u)", res, BRONZE, tail=v, dash="dash", width=3),
                ]
            )

        elif operation == OP_SCALE:
            res = c_val * u
            st.latex(
                r"c\mathbf{u}="
                + fmt_scalar(c_val)
                + fmt_vec_latex(u)
                + "="
                + fmt_vec_latex(res)
            )
            m1, m2 = st.columns(2)
            m1.metric("‖u‖", fmt_scalar(np.linalg.norm(u)))
            m2.metric("‖c·u‖", fmt_scalar(np.linalg.norm(res)))
            if abs(c_val) < EPS:
                st.caption("Scaling by zero collapses the vector to the origin.")
            else:
                direction = "same direction" if c_val > 0 else "reversed direction"
                stretch = (
                    "stretched"
                    if abs(c_val) > 1
                    else ("compressed" if abs(c_val) < 1 else "unchanged length")
                )
                st.caption(
                    f"Result keeps the {direction} and is {stretch} (scale factor |c| = {fmt_scalar(abs(c_val))})."
                )
            vectors.extend(
                [
                    make_vector_trace("u", u, MAROON),
                    make_vector_trace(f"{fmt_scalar(c_val)}·u", res, GOLD, width=4),
                ]
            )

        elif operation == OP_DOT:
            dot_val = float(u @ v)
            terms = " + ".join(f"({fmt_scalar(a)})({fmt_scalar(b)})" for a, b in zip(u, v))
            st.latex(r"\mathbf{u}\cdot\mathbf{v}=" + terms + "=" + fmt_scalar(dot_val))
            st.metric("Scalar Product (u · v)", fmt_scalar(dot_val))
            if abs(dot_val) < 1e-9:
                badge_bg, badge_fg, badge_txt = "#fcf5e3", "#8c6718", "Orthogonal (90°)"
            elif dot_val > 0:
                badge_bg, badge_fg, badge_txt = "#f9edf0", MAROON, "Acute Angle (< 90°)"
            else:
                badge_bg, badge_fg, badge_txt = "#f2e5e2", DEEP_MAROON, "Obtuse Angle (> 90°)"
            st.markdown(
                f'<span class="status-badge" style="background:{badge_bg};color:{badge_fg};">'
                f'{badge_txt}</span>',
                unsafe_allow_html=True,
            )
            vectors.extend(
                [make_vector_trace("u", u, MAROON), make_vector_trace("v", v, GOLD)]
            )
            if np.linalg.norm(v) > EPS:
                proj = (dot_val / float(v @ v)) * v
                vectors.append(
                    make_vector_trace("proj_v(u)", proj, ROSE_WINE, dash="dash", width=3)
                )
                arc_pts = sample_angle_arc(
                    u, v, 0.32 * min(np.linalg.norm(u), np.linalg.norm(v))
                )
                if arc_pts is not None:
                    arcs.append((arc_pts, "Angle θ", BRIGHT_GOLD, "solid"))

        elif operation == OP_CROSS:
            res = np.cross(u, v)
            det_rows = [
                r"\mathbf{i}&\mathbf{j}&\mathbf{k}",
                " & ".join(fmt_scalar(x) for x in u),
                " & ".join(fmt_scalar(x) for x in v),
            ]
            det_tex = r"\begin{vmatrix}" + r"\\".join(det_rows) + r"\end{vmatrix}"
            st.latex(r"\mathbf{u}\times\mathbf{v}=" + det_tex + "=" + fmt_vec_latex(res))
            m1, m2 = st.columns(2)
            m1.metric("Parallelogram Area ‖u×v‖", fmt_scalar(np.linalg.norm(res)))
            m2.metric("Check (u×v)·u ; ·v", f"{fmt_scalar(res @ u)} ; {fmt_scalar(res @ v)}")
            if np.linalg.norm(res) < EPS:
                st.caption("Zero vector result: u and v are parallel (or one is zero).")
            else:
                st.caption(
                    "Normal vector follows the right-hand rule and is perpendicular to both u and v."
                )
            vectors.extend(
                [
                    make_vector_trace("u", u, MAROON),
                    make_vector_trace("v", v, GOLD),
                    make_vector_trace("u × v", res, BRONZE, width=4),
                ]
            )
            polygons.append(
                (np.array([np.zeros(3), u, u + v, v]), "Spanned Plane", GOLD)
            )

        elif operation == OP_NORM:
            mag = float(np.linalg.norm(u))
            sq_terms = " + ".join(f"({fmt_scalar(x)})^2" for x in u)
            st.latex(r"\|\mathbf{u}\|=\sqrt{" + sq_terms + "}=" + fmt_scalar(mag))
            st.metric("Euclidean Length ‖u‖", fmt_scalar(mag))
            vectors.append(make_vector_trace("u", u, MAROON, width=4))
            if mag > EPS:
                unit_u = u / mag
                st.latex(
                    r"\hat{\mathbf{u}}=\frac{\mathbf{u}}{\|\mathbf{u}\|}="
                    + fmt_vec_latex(unit_u)
                )
                vectors.append(
                    make_vector_trace("unit vector û", unit_u, GOLD, dash="dash", width=3)
                )
                if dim == 2:
                    t = np.linspace(0, 2 * math.pi, 180)
                    circle = np.column_stack([mag * np.cos(t), mag * np.sin(t)])
                    arcs.append((circle, "Radius ‖u‖", WARM_SLATE, "dot"))
            else:
                st.caption("Zero vector has no defined unit direction.")

        elif operation == OP_ANGLE:
            nu, nv = float(np.linalg.norm(u)), float(np.linalg.norm(v))
            vectors.extend(
                [make_vector_trace("u", u, MAROON), make_vector_trace("v", v, GOLD)]
            )
            if nu < EPS or nv < EPS:
                warning_text = "Angle is undefined when either vector is the zero vector."
            else:
                dot_val = float(u @ v)
                cos_val = float(np.clip(dot_val / (nu * nv), -1.0, 1.0))
                theta = math.acos(cos_val)
                st.latex(
                    r"\cos\theta=\frac{\mathbf{u}\cdot\mathbf{v}}{\|\mathbf{u}\|\,\|\mathbf{v}\|}=\frac{"
                    + fmt_scalar(dot_val)
                    + "}{"
                    + fmt_scalar(nu)
                    + r"\cdot "
                    + fmt_scalar(nv)
                    + f"}}={cos_val:.4f}"
                )
                st.latex(
                    rf"\theta=\arccos({cos_val:.4f})={math.degrees(theta):.2f}^\circ"
                )
                m1, m2 = st.columns(2)
                m1.metric("Angle (Degrees)", f"{math.degrees(theta):.2f}°")
                m2.metric("Angle (Radians)", f"{theta:.4f}")
                arc_pts = sample_angle_arc(u, v, 0.36 * min(nu, nv))
                if arc_pts is not None:
                    arcs.append((arc_pts, "Angle θ", BRIGHT_GOLD, "solid"))

        elif operation == OP_PROJ:
            vectors.extend(
                [make_vector_trace("u", u, MAROON), make_vector_trace("v", v, GOLD)]
            )
            vv = float(v @ v)
            if vv < EPS:
                warning_text = "Projection onto the zero vector is undefined."
            else:
                dot_val = float(u @ v)
                proj = (dot_val / vv) * v
                ortho = u - proj
                st.latex(
                    r"\mathrm{proj}_{\mathbf{v}}\mathbf{u}=\frac{\mathbf{u}\cdot\mathbf{v}}{\mathbf{v}\cdot\mathbf{v}}\mathbf{v}=\frac{"
                    + fmt_scalar(dot_val)
                    + "}{"
                    + fmt_scalar(vv)
                    + "}"
                    + fmt_vec_latex(v)
                    + "="
                    + fmt_vec_latex(proj)
                )
                st.metric("Scalar Component comp_v(u)", fmt_scalar(dot_val / math.sqrt(vv)))
                st.latex(
                    r"\mathbf{u}_{\perp}=\mathbf{u}-\mathrm{proj}_{\mathbf{v}}\mathbf{u}="
                    + fmt_vec_latex(ortho)
                )
                vectors.extend(
                    [
                        make_vector_trace("proj_v(u)", proj, DEEP_MAROON, width=4),
                        make_vector_trace("orthogonal u⊥", ortho, BRONZE, tail=proj, dash="dash", width=3),
                    ]
                )

        if warning_text:
            st.warning(warning_text)

    with plot_col:
        st.subheader(f"Interactive {dim}D Plot")
        fig = (
            build_2d_figure(vectors, polygons, arcs)
            if dim == 2
            else build_3d_figure(vectors, polygons, arcs)
        )
        st.plotly_chart(fig, theme=None)
        if dim == 3:
            st.caption("Drag to orbit, scroll to zoom, and double-click to reset view.")


# =====================================================================
# MENU 3: Image Transformations
# =====================================================================
def generate_sample_artwork(width: int = 440, height: int = 320) -> Image.Image:
    """Create a crisp asymmetric gold-and-maroon emblem so rotation/reflection are obvious."""
    canvas = Image.new("RGBA", (width, height), (250, 244, 232, 255))
    draw = ImageDraw.Draw(canvas)

    for gx in range(0, width, 40):
        draw.line([(gx, 0), (gx, height)], fill=(228, 214, 186, 255), width=1)
    for gy in range(0, height, 40):
        draw.line([(0, gy), (width, gy)], fill=(228, 214, 186, 255), width=1)

    draw.rectangle([258, 74, 286, 130], fill=(196, 150, 44, 255))
    draw.polygon([(118, 150), (220, 66), (322, 150)], fill=(123, 30, 50, 255))
    draw.rectangle([144, 150, 296, 254], fill=(245, 235, 215, 255), outline=(123, 30, 50, 255), width=4)
    draw.rectangle([168, 186, 206, 254], fill=(196, 150, 44, 255))
    draw.ellipse([236, 174, 274, 212], fill=(159, 59, 84, 255))

    draw.ellipse([20, 20, 56, 56], fill=(123, 30, 50, 255))
    draw.line([(330, 218), (400, 218)], fill=(196, 150, 44, 255), width=8)
    draw.polygon([(392, 198), (420, 218), (392, 238)], fill=(196, 150, 44, 255))

    draw.rectangle([0, 0, width - 1, height - 1], outline=(123, 30, 50, 255), width=5)
    draw.text((22, height - 28), "SAMPLE", fill=(123, 30, 50, 255))
    return canvas


def build_transform_matrix(kind: str, w: int, h: int):
    """Render parameter controls and return (3x3 matrix, summary dict, symbolic LaTeX)."""
    if kind == "Rotation":
        angle = st.slider("Rotation Angle θ (degrees, CCW)", -360, 360, 35)
        rad = math.radians(angle)
        cos_a, sin_a = math.cos(rad), math.sin(rad)
        mat = np.array([[cos_a, -sin_a, 0.0], [sin_a, cos_a, 0.0], [0.0, 0.0, 1.0]])
        sym = r"\begin{bmatrix}\cos\theta & -\sin\theta & 0 \\ \sin\theta & \cos\theta & 0 \\ 0 & 0 & 1\end{bmatrix}"
        return mat, {"Angle θ": f"{angle}°"}, sym

    if kind == "Scaling":
        lock_ratio = st.checkbox("Lock aspect ratio (sx = sy)", value=True)
        sx = st.slider("Horizontal Scale (sx)", 0.2, 3.0, 1.4, 0.1)
        sy = sx if lock_ratio else st.slider("Vertical Scale (sy)", 0.2, 3.0, 1.0, 0.1)
        mat = np.array([[sx, 0.0, 0.0], [0.0, sy, 0.0], [0.0, 0.0, 1.0]])
        sym = r"\begin{bmatrix}s_x & 0 & 0 \\ 0 & s_y & 0 \\ 0 & 0 & 1\end{bmatrix}"
        return mat, {"sx": sx, "sy": sy}, sym

    if kind == "Reflection":
        axes_map = {
            "Across X-axis (y → −y)": (
                np.array([[1.0, 0.0], [0.0, -1.0]]),
                r"\begin{bmatrix}1 & 0 & 0 \\ 0 & -1 & 0 \\ 0 & 0 & 1\end{bmatrix}",
            ),
            "Across Y-axis (x → −x)": (
                np.array([[-1.0, 0.0], [0.0, 1.0]]),
                r"\begin{bmatrix}-1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1\end{bmatrix}",
            ),
            "Across line y = x": (
                np.array([[0.0, 1.0], [1.0, 0.0]]),
                r"\begin{bmatrix}0 & 1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 1\end{bmatrix}",
            ),
            "Across line y = −x": (
                np.array([[0.0, -1.0], [-1.0, 0.0]]),
                r"\begin{bmatrix}0 & -1 & 0 \\ -1 & 0 & 0 \\ 0 & 0 & 1\end{bmatrix}",
            ),
            "Through Center Origin": (
                np.array([[-1.0, 0.0], [0.0, -1.0]]),
                r"\begin{bmatrix}-1 & 0 & 0 \\ 0 & -1 & 0 \\ 0 & 0 & 1\end{bmatrix}",
            ),
            "Across Custom Line at Angle α": (
                None,
                r"\begin{bmatrix}\cos 2\alpha & \sin 2\alpha & 0 \\ \sin 2\alpha & -\cos 2\alpha & 0 \\ 0 & 0 & 1\end{bmatrix}",
            ),
        }
        chosen = st.selectbox("Reflection Axis", list(axes_map.keys()))
        linear_block, sym = axes_map[chosen]
        meta = {"Axis": chosen}
        if linear_block is None:
            alpha = st.slider("Line Angle α (degrees)", -180, 180, 30)
            t = math.radians(2 * alpha)
            linear_block = np.array(
                [[math.cos(t), math.sin(t)], [math.sin(t), -math.cos(t)]]
            )
            meta["α"] = f"{alpha}°"
        mat = np.eye(3)
        mat[:2, :2] = linear_block
        return mat, meta, sym

    if kind == "Shearing":
        mode = st.radio(
            "Shear Direction",
            ["Horizontal (x' = x + kx·y)", "Vertical (y' = y + ky·x)", "Combined"],
            horizontal=True,
        )
        kx = ky = 0.0
        if mode.startswith("Horizontal") or mode == "Combined":
            kx = st.slider("Horizontal Shear Factor (kx)", -1.5, 1.5, 0.45, 0.05)
        if mode.startswith("Vertical") or mode == "Combined":
            ky = st.slider("Vertical Shear Factor (ky)", -1.5, 1.5, 0.35, 0.05)
        mat = np.array([[1.0, kx, 0.0], [ky, 1.0, 0.0], [0.0, 0.0, 1.0]])
        sym = r"\begin{bmatrix}1 & k_x & 0 \\ k_y & 1 & 0 \\ 0 & 0 & 1\end{bmatrix}"
        return mat, {"kx": kx, "ky": ky}, sym

    tx = st.slider("Horizontal Shift tx (px, + right)", -w, w, 60, 5)
    ty = st.slider("Vertical Shift ty (px, + up)", -h, h, 35, 5)
    mat = np.array([[1.0, 0.0, float(tx)], [0.0, 1.0, float(ty)], [0.0, 0.0, 1.0]])
    sym = r"\begin{bmatrix}1 & 0 & t_x \\ 0 & 1 & t_y \\ 0 & 0 & 1\end{bmatrix}"
    return mat, {"tx": f"{tx} px", "ty": f"{ty} px"}, sym


def corners_homogeneous(w: int, h: int) -> np.ndarray:
    """Return image boundary corners in centered Cartesian coordinates (+y up)."""
    return np.array(
        [
            [-w / 2, -h / 2, 1.0],
            [w / 2, -h / 2, 1.0],
            [w / 2, h / 2, 1.0],
            [-w / 2, h / 2, 1.0],
        ]
    ).T


def warp_image(img: Image.Image, M: np.ndarray, max_dim: int = 3000) -> Image.Image:
    w, h = img.size
    warped_corners = M @ corners_homogeneous(w, h)
    out_w = int(min(max(math.ceil(2 * np.max(np.abs(warped_corners[0]))), 1), max_dim))
    out_h = int(min(max(math.ceil(2 * np.max(np.abs(warped_corners[1]))), 1), max_dim))

    px_to_math_out = np.array(
        [[1.0, 0.0, -out_w / 2], [0.0, -1.0, out_h / 2], [0.0, 0.0, 1.0]]
    )
    math_to_px_in = np.array(
        [[1.0, 0.0, w / 2], [0.0, -1.0, h / 2], [0.0, 0.0, 1.0]]
    )
    affine_map = math_to_px_in @ np.linalg.inv(M) @ px_to_math_out
    coeffs = tuple(affine_map[:2, :].ravel())
    return img.transform(
        (out_w, out_h),
        Image.Transform.AFFINE,
        coeffs,
        resample=Image.Resampling.BILINEAR,
        fillcolor=(0, 0, 0, 0),
    )


def render_image_transformations() -> None:
    st.markdown("### 🖼️ Image Transformations")
    st.caption(
        "Apply 2D homogeneous transformations relative to the image center (+y axis pointing upward)."
    )

    top_up, top_kind = st.columns([1.3, 1], gap="large")
    with top_up:
        uploaded = st.file_uploader(
            "Upload Image (PNG, JPG, JPEG, WEBP, BMP)",
            type=["png", "jpg", "jpeg", "webp", "bmp"],
        )
    with top_kind:
        transform_kind = st.selectbox(
            "Transformation Type",
            ["Rotation", "Scaling", "Reflection", "Shearing", "Translation"],
        )

    if uploaded is not None:
        try:
            src_img = ImageOps.exif_transpose(Image.open(uploaded)).convert("RGBA")
            src_img.thumbnail((720, 720))
        except Exception:
            st.error("Unable to read that image file. Please try another format.")
            return
    else:
        src_img = generate_sample_artwork()
        st.info(
            "Using the built-in asymmetric emblem. Upload your own photo above to test custom images."
        )

    w, h = src_img.size

    p_left, p_right = st.columns([1.55, 1], gap="large")
    with p_left:
        M, params_dict, sym_latex = build_transform_matrix(transform_kind, w, h)
    with p_right:
        transparent_bg = st.checkbox("Transparent canvas (PNG)", value=False)
        bg_hex = "#FFFFFF" if transparent_bg else st.color_picker("Canvas Fill", "#FAF4E8")
        export_fmt = st.radio("Download Format", ["PNG", "JPEG"], horizontal=True)

    det_val = float(np.linalg.det(M[:2, :2]))
    st.divider()

    if abs(det_val) < 1e-6:
        st.error(
            "Singular matrix detected (determinant ≈ 0). Adjust the parameters so the transformation stays invertible."
        )
        return

    transformed = warp_image(src_img, M)
    if not transparent_bg:
        fill_layer = Image.new("RGBA", transformed.size, bg_hex)
        fill_layer.alpha_composite(transformed)
        preview_img = fill_layer
    else:
        preview_img = transformed

    out_buffer = io.BytesIO()
    if export_fmt == "JPEG":
        rgb_layer = Image.new("RGBA", preview_img.size, bg_hex)
        rgb_layer.alpha_composite(preview_img)
        rgb_layer.convert("RGB").save(out_buffer, format="JPEG", quality=92)
        mime_type, ext = "image/jpeg", "jpg"
    else:
        preview_img.save(out_buffer, format="PNG")
        mime_type, ext = "image/png", "png"

    g_before, g_after = st.columns(2, gap="large")
    with g_before:
        st.subheader("Original Image")
        st.image(src_img, caption=f"{w} × {h} px")
    with g_after:
        st.subheader(f"Transformed ({transform_kind})")
        st.image(preview_img, caption=f"{preview_img.size[0]} × {preview_img.size[1]} px")
        st.download_button(
            f"⬇️ Download Result ({export_fmt})",
            data=out_buffer.getvalue(),
            file_name=f"transformed_{transform_kind.lower()}.{ext}",
            mime=mime_type,
        )

    st.divider()

    m_col, frame_col = st.columns([1.05, 1.2], gap="large")
    with m_col:
        st.subheader("Matrix Inspector")
        summary_str = " · ".join(
            f"**{k}:** {fmt_scalar(v) if isinstance(v, (int, float, np.floating)) else v}"
            for k, v in params_dict.items()
        )
        st.markdown(summary_str)
        st.latex(r"M_{\text{symbolic}} = " + sym_latex)
        st.latex(r"M = " + fmt_mat_latex(M))
        st.latex(
            r"\begin{bmatrix} x' \\ y' \\ 1 \end{bmatrix} = M \begin{bmatrix} x \\ y \\ 1 \end{bmatrix}"
        )

        orient_label = (
            "Orientation Preserved"
            if det_val > 0
            else "Orientation Reversed (Reflection)"
        )
        orient_bg = "#fcf5e3" if det_val > 0 else "#f9edf0"
        orient_fg = "#8c6718" if det_val > 0 else MAROON
        st.metric("Determinant det(M₂ₓ₂) — Area Factor", fmt_scalar(det_val))
        st.markdown(
            f'<span class="status-badge" style="background:{orient_bg};color:{orient_fg};">'
            f'{orient_label}</span>',
            unsafe_allow_html=True,
        )

        with st.expander("View Inverse Matrix (M⁻¹)"):
            st.latex(r"M^{-1} = " + fmt_mat_latex(np.linalg.inv(M)))
            st.caption("Applying M⁻¹ maps every transformed coordinate back to the original image.")

    with frame_col:
        st.subheader("Frame & Basis Deformation")
        orig_corners = corners_homogeneous(w, h)[:2].T
        new_corners = (M @ corners_homogeneous(w, h))[:2].T
        scale_len = 0.35 * min(w, h)
        origin_t = (M @ np.array([0.0, 0.0, 1.0]))[:2]
        e1_t = (M @ np.array([scale_len, 0.0, 1.0]))[:2]
        e2_t = (M @ np.array([0.0, scale_len, 1.0]))[:2]

        frame_vecs = [
            make_vector_trace("e₁ (original)", [scale_len, 0.0], WARM_SLATE, dash="dot", width=2),
            make_vector_trace("e₂ (original)", [0.0, scale_len], WARM_SLATE, dash="dot", width=2),
            make_vector_trace("M·e₁ (transformed)", e1_t, MAROON, tail=origin_t, width=3),
            make_vector_trace("M·e₂ (transformed)", e2_t, GOLD, tail=origin_t, width=3),
        ]
        frame_polys = [
            (orig_corners, "Original Frame", GOLD),
            (new_corners, "Transformed Frame", MAROON),
        ]
        st.plotly_chart(build_2d_figure(frame_vecs, frame_polys), theme=None)


# =====================================================================
# Entry Point
# =====================================================================
def main() -> None:
    inject_studio_theme()
    if "active_view" not in st.session_state:
        st.session_state["active_view"] = MENU_TEAM

    current = render_sidebar_nav()
    if current == MENU_TEAM:
        render_team_profile()
    elif current == MENU_VECTORS:
        render_vector_operations()
    else:
        render_image_transformations()

    st.markdown(
        '<div class="footer-note">'
        'LinAlg Studio • Enjel Monalisa Liberti (004202500090) · '
        'Muhammad Akram Mansur (004202500140) · '
        'Tongam Partahi Simamora (004202500043)'
        '</div>',
        unsafe_allow_html=True,
    )


main()
