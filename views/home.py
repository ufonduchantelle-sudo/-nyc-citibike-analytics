
import base64
from pathlib import Path
from html import escape

import streamlit as st


IMAGES = (
    Path(__file__).resolve().parent.parent
    / "assets"
    / "images"
    / "web"
)


# ========================================
# REUSABLE PHOTOGRAPHIC COMPONENT
# ========================================

@st.cache_data(show_spinner=False, max_entries=12)
def image_uri(filename):
    image_data = (IMAGES / filename).read_bytes()
    encoded = base64.b64encode(image_data).decode("ascii")
    return f"data:image/webp;base64,{encoded}"


def photograph(filename, credit, alt, variant="research"):

    st.html(f"""
    <figure class="site-photograph photograph-{variant}">
        <img
            src="{image_uri(filename)}"
            alt="{escape(alt, quote=True)}"
        >
        <figcaption>
            {escape(credit)}
        </figcaption>
    </figure>
    """)


# ========================================
# RESEARCH DIRECTORY
# ========================================

RESEARCH_SECTIONS = [
    (
        "01",
        "Overview",
        "The network at a glance.",
        "Explore ridership, station activity and overall "
        "network performance.",
        "allen-boguslavsky.webp",
        "Allen Boguslavsky / Pexels"
    ),
    (
        "02",
        "Rider Behavior",
        "The people behind the pedals.",
        "Discover how members and casual riders differ "
        "in their travel patterns.",
        "chrishardy.webp",
        "Chris Hardy / Unsplash"
    ),
    (
        "03",
        "Station Explorer",
        "A closer look at the network.",
        "Investigate station activity, hourly demand "
        "and recorded trip flows.",
        "mrwhittington.webp",
        "Mr Whittington / Pexels"
    ),
    (
        "04",
        "Geospatial Analysis",
        "The geography of movement.",
        "Explore the spatial distribution of New York's "
        "bike-sharing activity.",
        "taylorrooney.webp",
        "Taylor Rooney / Unsplash"
    ),
    (
        "05",
        "Statistical Insights",
        "Beyond descriptive analytics.",
        "Examine hypothesis tests, effect sizes "
        "and statistical modeling.",
        "jayjoshi.webp",
        "Jay Joshi / Unsplash"
    ),
    (
        "06",
        "Business Insights",
        "From evidence to strategy.",
        "Translate analytical findings into business "
        "and operational opportunities.",
        "scottwydenkivowitz.webp",
        "Scott Wyden Kivowitz / Unsplash"
    )
]


def research_card(pages, section):

    number, page, title, description, image, credit = section

    with st.container(key=f"editorial_card_{number}"):

        photograph(
            filename=image,
            credit=credit,
            alt=f"Urban mobility photograph for {page}",
            variant="research"
        )

        st.html(f"""
        <div class="editorial-card-content">

            <div class="editorial-card-label">
                {number} / {page}
            </div>

            <h3 class="editorial-card-title">
                {title}
            </h3>

            <p class="editorial-card-description">
                {description}
            </p>

        </div>
        """)

        if st.button(
            "Explore research ↗",
            key=f"explore_{number}",
            width="stretch"
        ):
            st.switch_page(pages[page])


# ========================================
# HOMEPAGE
# ========================================

def render(pages):

    # HERO

    with st.container(key="home_hero"):

        left, right = st.columns(
            [0.9, 1.1],
            gap="large",
            vertical_alignment="center"
        )

        with left:

            with st.container(key="hero_copy"):

                st.html("""
                <div class="hero-eyebrow">
                    AN URBAN MOBILITY STUDY / 2026
                </div>

                <h1 class="hero-title">
                    A city<br>in motion.
                </h1>

                <div class="hero-description">
                    Nearly one million journeys.
                    An interconnected city.
                    A deeper understanding of how
                    New York moves.
                </div>
                """)

                if st.button(
                    "Explore the research ↗",
                    key="hero_explore"
                ):
                    st.switch_page(pages["Overview"])

                st.html("""
                <div class="hero-byline">
                    NEW YORK CITY · SEPTEMBER 2026
                    <br>
                    Research by Chantelle Ufondu
                </div>
                """)

        with right:

            photograph(
                filename="hero.webp",
                credit="Diogo Miranda / Pexels",
                alt="Citi Bike bicycles on a New York City street",
                variant="hero"
            )


    # KEY FIGURES

    with st.container(key="home_metrics"):

        st.html("""
        <div class="home-metric-grid">

            <div class="home-metric">
                <span>01 / RIDERSHIP</span>
                <strong>982,319</strong>
                <small>Journeys analyzed</small>
            </div>

            <div class="home-metric">
                <span>02 / NETWORK</span>
                <strong>2,361</strong>
                <small>Departure stations</small>
            </div>

            <div class="home-metric">
                <span>03 / MOBILITY</span>
                <strong>12.5 min</strong>
                <small>Average journey</small>
            </div>

        </div>
        """)


    # RESEARCH DIRECTORY

    with st.container(key="editorial_directory"):

        st.html("""
        <div class="directory-intro">

            <div class="section-eyebrow">
                THE RESEARCH / 01—06
            </div>

            <h2>One city. Six perspectives.</h2>

            <p>
                From individual journeys to network-wide
                patterns, explore the data shaping our
                understanding of urban mobility.
            </p>

        </div>
        """)

        for index in range(0, len(RESEARCH_SECTIONS), 2):

            left, right = st.columns(
                [1, 1],
                gap="large"
            )

            with left:
                research_card(
                    pages,
                    RESEARCH_SECTIONS[index]
                )

            with right:
                research_card(
                    pages,
                    RESEARCH_SECTIONS[index + 1]
                )


    # METHODOLOGY

    with st.container(key="home_methodology"):

        left, right = st.columns(
            [1, 1.5],
            vertical_alignment="center",
            gap="large"
        )

        with left:

            photograph(
                filename="jerrey.webp",
                credit="Jer Rey / Pexels",
                alt="New York City urban mobility photograph",
                variant="methodology"
            )

        with right:

            st.html("""
            <div class="section-eyebrow">
                BEHIND THE RESEARCH
            </div>

            <h2>Every insight has a process.</h2>

            <p>
                Explore the data preparation,
                statistical methods, technical
                implementation and limitations
                underpinning this research.
            </p>
            """)

            st.page_link(
                pages["Methodology"],
                label="Discover the methodology ↗"
            )
