
from pathlib import Path
import streamlit as st
import plotly.io as pio
import plotly.graph_objects as go

# Brand colors
BLUE = "#0065B3"
NAVY = "#003B70"
SKY = "#65B5E8"
RED = "#ED1C24"
ICE = "#EAF3FB"
WHITE = "#FFFFFF"
MUTED = "#64748B"
TEXT = "#172B4D"
BORDER = "#DDE5EE"

COLOR_SEQUENCE = [
    BLUE,
    SKY,
    NAVY,
    RED,
    "#8BA4B8",
    "#36A3A0"
]

RIDER_COLORS = {
    "member": BLUE,
    "casual": SKY
}

BIKE_COLORS = {
    "electric bike": BLUE,
    "classic bike": "#8BA4B8"
}


def apply_theme():

    # Load the complete design system
    assets_dir = Path(__file__).resolve().parent / "assets"

    stylesheets = [
        "styles.css",
        "analytics.css",
        "website.css"
    ]

    for filename in stylesheets:
        st.html(assets_dir / filename)

    # Global Plotly theme
    pio.templates["citibike"] = go.layout.Template(
        layout=go.Layout(
            font=dict(
                family="Public Sans, Arial, sans-serif",
                size=13,
                color=TEXT
            ),
            title=dict(
                font=dict(
                    family="Space Grotesk, Arial, sans-serif",
                    size=18,
                    color=NAVY
                ),
                x=0.02
            ),
            paper_bgcolor=WHITE,
            plot_bgcolor=WHITE,
            colorway=COLOR_SEQUENCE,
            margin=dict(l=40, r=25, t=65, b=45),
            hoverlabel=dict(
                bgcolor=NAVY,
                font_color=WHITE,
                font_size=12
            ),
            xaxis=dict(
                gridcolor="#EDF2F7",
                linecolor=BORDER,
                zeroline=False,
                automargin=True
            ),
            yaxis=dict(
                gridcolor="#EDF2F7",
                linecolor=BORDER,
                zeroline=False,
                automargin=True
            ),
            legend=dict(
                bgcolor="rgba(0,0,0,0)",
                font=dict(size=12)
            )
        )
    )

    pio.templates.default = "citibike"
