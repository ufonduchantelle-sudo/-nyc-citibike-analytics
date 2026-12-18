import streamlit as st
import pandas as pd
import plotly.express as px
import streamlit.components.v1 as components
from pathlib import Path
from data_loader import load_data


def render():
    df = load_data()


    st.header("Behind the analysis")
    st.caption(
        "An overview of the dataset, analytical approach, "
        "statistical techniques, and study limitations."
    )

    st.markdown("""
    <div class="research-workflow">
        <div class="workflow-step">
            <span>01</span>
            <strong>Collect</strong>
            <small>Trip-level data</small>
        </div>
        <div class="workflow-arrow">&#8594;</div>
        <div class="workflow-step">
            <span>02</span>
            <strong>Prepare</strong>
            <small>Cleaning & transformation</small>
        </div>
        <div class="workflow-arrow">&#8594;</div>
        <div class="workflow-step">
            <span>03</span>
            <strong>Explore</strong>
            <small>Descriptive & spatial analysis</small>
        </div>
        <div class="workflow-arrow">&#8594;</div>
        <div class="workflow-step">
            <span>04</span>
            <strong>Test</strong>
            <small>Statistical inference</small>
        </div>
        <div class="workflow-arrow">&#8594;</div>
        <div class="workflow-step">
            <span>05</span>
            <strong>Translate</strong>
            <small>Business insights</small>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    # 1. RESEARCH OBJECTIVE
    st.subheader("01 | Research Objective")

    st.write(
        "This project examines NYC Citi Bike ridership patterns "
        "to understand customer behavior, temporal demand, "
        "station-level trip activity, and geographic mobility. "
        "The objective is to translate observed patterns into "
        "evidence-based opportunities for transportation planning, "
        "customer strategy, and network operations."
    )

    st.divider()

    # 2. DATASET OVERVIEW
    st.subheader("02 | Dataset Overview")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Original Records", "982,855")

    with col2:
        st.metric("Cleaned Records", f"{len(df):,}")

    with col3:
        st.metric(
            "Records Retained",
            f"{len(df) / 982855 * 100:.2f}%"
        )

    st.write(
        "The dataset contains trip-level records, including "
        "ride timestamps, rider membership category, bicycle "
        "type, trip duration, and station locations."
    )

    st.divider()

    # 3. DATA PREPARATION
    st.subheader("03 | Data Preparation")

    st.write(
        "Data preparation focused on improving the consistency "
        "and reliability of trip-level observations before analysis."
    )

    st.markdown(
        """
        **Preparation steps**

        1. Reviewed missing station information and recovered
           records where reliable information was available.
        2. Removed observations that could not be reliably retained.
        3. Checked for duplicate trip records.
        4. Calculated trip duration in minutes.
        5. Derived temporal variables for hourly and
           time-of-day analysis.
        """
    )

    st.divider()

    # 4. ANALYTICAL FRAMEWORK
    st.subheader("04 | Analytical Framework")

    st.write(
        "The analysis combines exploratory visualization, "
        "statistical inference, and operational investigation."
    )

    tab1, tab2, tab3 = st.tabs(
        ["Behavior & Demand", "Geospatial Analysis", "Statistical Testing"]
    )

    with tab1:
        st.markdown(
            """
            **Descriptive and temporal analysis**

            - Measured overall ridership and average trip duration.
            - Compared member and casual rider activity.
            - Examined hourly and time-of-day trip patterns.
            - Evaluated station-level trip starts and ends.
            """
        )

    with tab2:
        st.markdown(
            """
            **Spatial and operational analysis**

            - Visualized geographic trip activity using
              interactive maps and heatmaps.
            - Explored station-level spatial patterns.
            - Calculated net trip inflow as recorded trip
              ends minus trip starts.
            - Identified stations for further operational
              investigation.
            """
        )

    with tab3:
        st.markdown(
            """
            **Statistical investigations**

            Four hypothesis-driven analyses were conducted
            to evaluate differences and associations
            in rider behavior.

            Expand the methods below for details.
            """
        )

        with st.expander("1. Welch's Independent-Samples T-Test"):
            st.write(
                "Compared mean trip duration between casual "
                "riders and members. Welch's test accommodates "
                "unequal sample sizes and variances. "
                "A 95% confidence interval and Cohen's d "
                "were used to assess precision and effect size."
            )

        with st.expander("2. Chi-Square Test of Independence"):
            st.write(
                "Tested the association between rider type "
                "and four time-of-day categories. "
                "Cramér's V was used to evaluate "
                "the strength of the association."
            )

        with st.expander("3. Two-Proportion Z-Test"):
            st.write(
                "Compared the proportion of electric-bike "
                "trips between casual riders and members."
            )

        with st.expander("4. Two-Way ANOVA & Robust Regression"):
            st.write(
                "Examined the interaction between rider type "
                "and bicycle type in relation to trip duration. "
                "HC3 heteroskedasticity-robust standard errors "
                "were used, followed by a sensitivity analysis "
                "excluding trips above the dataset-wide "
                "99th percentile of duration."
            )

    st.divider()


    # 5. TECHNICAL IMPLEMENTATION
    st.subheader("05 | Technical Implementation")

    st.caption(
        "Optimizing data storage and interactive "
        "dashboard performance."
    )

    col1, col2, col3 = st.columns(3)

    col1.metric("Original data memory", "231.57 MB")
    col2.metric("Optimized data memory", "88.21 MB")
    col3.metric("Memory reduction", "61.91%")

    st.markdown("""
    <div class="comparison-row">
        <span class="comparison-label">Original</span>
        <div class="comparison-track">
            <div class="comparison-fill"
                 style="width:100%;background:#8BA4B8;">
            </div>
        </div>
        <span class="comparison-value">231.57</span>
    </div>

    <div class="comparison-row">
        <span class="comparison-label">Optimized</span>
        <div class="comparison-track">
            <div class="comparison-fill"
                 style="width:38.09%;background:#0065B3;">
            </div>
        </div>
        <span class="comparison-value">88.21</span>
    </div>
    """, unsafe_allow_html=True)

    st.caption(
        "Measured DataFrame memory usage in MB during "
        "local data preparation, not total application memory."
    )

    with st.expander("Data engineering and optimization"):
        st.markdown("""
        - Columnar data storage using Apache Parquet
          with Zstandard compression.
        - Categorical encoding of repetitive string fields.
        - Precomputed temporal variables.
        - Cached dataset loading using Streamlit.
        - Selective column filtering for station analysis.
        - Pre-rendered interactive geospatial maps.
        - Round-trip validation of the optimized dataset.
        """)

    with st.expander("Technology stack"):
        st.markdown("""
        **Data processing:** Python, Pandas, NumPy, PyArrow

        **Statistical analysis:** SciPy, Statsmodels, mpmath

        **Visualization:** Plotly, Folium

        **Application development:** Streamlit, HTML, CSS

        **Version control:** Git, GitHub
        """)

    st.divider()

    # 6. STUDY LIMITATIONS
    st.subheader("06 | Study Limitations")

    st.write(
        "Findings should be interpreted within the constraints "
        "of the available trip-level data."
    )

    with st.expander("Observational Data & Causality"):
        st.write(
            "The analysis identifies associations rather than "
            "causal relationships. Pricing, weather, trip purpose, "
            "route characteristics, and bike availability "
            "were not controlled for."
        )

    with st.expander("Statistical Inference"):
        st.write(
            "Individual riders may contribute multiple trips, "
            "so independence cannot be fully verified. "
            "The large sample size can also produce very small "
            "p-values for modest differences. Effect sizes "
            "and practical significance are therefore important."
        )

    with st.expander("Trip Duration & Outliers"):
        st.write(
            "Trip durations are right-skewed, with some unusually "
            "long observations. A sensitivity analysis excluding "
            "the longest 1% of trips was conducted to assess "
            "the robustness of the interaction model."
        )

    with st.expander("Station Coverage & Net Trip Flow"):
        st.write(
            "The dataset contains unequal numbers of unique "
            "starting and ending station IDs. Net trip inflow "
            "represents recorded trip ends minus starts, "
            "not actual bike inventory changes. Operator-led "
            "rebalancing and station availability are not observed."
        )

    st.info(
        "Interpretation principle: Statistical significance "
        "does not necessarily imply operational importance. "
        "Business recommendations are exploratory and require "
        "validation with additional customer and operational data."
    )

