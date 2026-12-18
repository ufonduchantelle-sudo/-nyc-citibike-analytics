import streamlit as st
import pandas as pd
import plotly.express as px
import streamlit.components.v1 as components
from pathlib import Path


def render():

    st.header("From evidence to strategy")

    st.caption(
        "Translating 982,319 trip records into opportunities "
        "for business decision-making."
    )

    # Strategic priorities
    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="strategy-card">
            <span class="strategy-number">01</span>
            <h4>Customer strategy</h4>
            <p>Rider segmentation</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="strategy-card">
            <span class="strategy-number">02</span>
            <h4>Fleet planning</h4>
            <p>Bike utilization</p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="strategy-card">
            <span class="strategy-number">03</span>
            <h4>Network operations</h4>
            <p>Station imbalances</p>
        </div>
        """, unsafe_allow_html=True)

    st.divider()

    # 01 — CUSTOMER STRATEGY
    st.markdown(
        '<div class="section-eyebrow">'
        '01 / CUSTOMER STRATEGY</div>',
        unsafe_allow_html=True
    )

    st.header("Investigate rider segmentation")

    st.caption("Evidence from the analysis")

    col1, col2, col3 = st.columns(3)

    col1.metric("Casual duration gap", "+5.37 min")
    col2.metric("Casual e-bike share", "77.62%")
    col3.metric("Member e-bike share", "71.49%")

    st.subheader("Electric-bike utilization")

    for label, value, color in [
        ("Casual riders", 77.62, "#65B5E8"),
        ("Members", 71.49, "#0065B3")
    ]:
        st.markdown(f"""
        <div class="comparison-row">
            <span class="comparison-label">{label}</span>
            <div class="comparison-track">
                <div class="comparison-fill"
                     style="width:{value}%;
                            background:{color};">
                </div>
            </div>
            <span class="comparison-value">
                {value:.2f}%
            </span>
        </div>
        """, unsafe_allow_html=True)

    st.caption(
        "Among casual riders, classic-bike trips also "
        "average 4.88 minutes longer than electric-bike trips."
    )

    col1, col2 = st.columns(2, gap="large")

    with col1:
        st.subheader("Business opportunity")

        st.write(
            "Improve customer experience, membership "
            "offerings and pricing strategies by understanding "
            "differences in rider behavior."
        )

    with col2:
        st.subheader("Recommended action")

        st.write(
            "Conduct further segmentation using trip "
            "frequency, duration, location and bike type. "
            "Supplement with customer research to distinguish "
            "commuting, recreation and other trip purposes."
        )

    with st.expander("Validation required before implementation"):
        st.markdown("""
        Before introducing new pricing or membership offerings,
        evaluate:

        - Customer willingness to pay
        - Existing pricing structures
        - Bike availability
        - Financial implications of proposed changes
        """)

    st.divider()

    # 02 — FLEET PLANNING
    st.markdown(
        '<div class="section-eyebrow">'
        '02 / FLEET PLANNING</div>',
        unsafe_allow_html=True
    )

    st.header("Evaluate fleet allocation")

    st.caption("Evidence from the analysis")

    col1, col2, col3 = st.columns(3)

    col1.metric("Member morning trips", "21.3%")
    col2.metric("Casual morning trips", "12.9%")
    col3.metric("E-bike utilization gap", "6.14 pp")

    st.subheader("Morning trip share")

    for label, value, color in [
        ("Members", 21.3, "#0065B3"),
        ("Casual riders", 12.9, "#65B5E8")
    ]:
        st.markdown(f"""
        <div class="comparison-row">
            <span class="comparison-label">{label}</span>
            <div class="comparison-track">
                <div class="comparison-fill"
                     style="width:{value}%;
                            background:{color};">
                </div>
            </div>
            <span class="comparison-value">
                {value:.1f}%
            </span>
        </div>
        """, unsafe_allow_html=True)

    st.caption(
        "Casual riders have relatively higher shares of "
        "midday and nighttime trips."
    )

    col1, col2 = st.columns(2, gap="large")

    with col1:
        st.subheader("Business opportunity")

        st.write(
            "Support more responsive fleet planning and "
            "bike availability by understanding utilization "
            "across locations, rider segments and times of day."
        )

    with col2:
        st.subheader("Recommended action")

        st.write(
            "Analyze electric- and classic-bike departures "
            "by station, hour and rider type. Prioritize "
            "locations for further investigation into fleet "
            "composition and availability."
        )

    with st.expander("Validation required before implementation"):
        st.markdown("""
        Compare observed trip activity with:

        - Real-time bike availability
        - Station capacity
        - Rebalancing records
        - Unmet demand

        Observed utilization does not necessarily establish
        rider preference or optimal fleet composition.
        """)

    st.divider()

    # 03 — NETWORK OPERATIONS
    st.markdown(
        '<div class="section-eyebrow">'
        '03 / NETWORK OPERATIONS</div>',
        unsafe_allow_html=True
    )

    st.header("Investigate station-level imbalances")

    st.caption("Station spotlight")

    st.subheader("Pier 61 at Chelsea Piers")

    col1, col2, col3 = st.columns(3)

    col1.metric("Trip departures", "3,450")
    col2.metric("Trip arrivals", "8,524")
    col3.metric("Net trip inflow", "+5,074")

    st.markdown("""
    <div class="station-flow-visual">
        <div class="flow-endpoint">
            <span>Departures</span>
            <strong>3,450</strong>
        </div>
        <div class="flow-arrow">
            &#8592;
        </div>
        <div class="flow-station">
            <span>STATION</span>
            <strong>Pier 61</strong>
        </div>
        <div class="flow-arrow">
            &#8592;
        </div>
        <div class="flow-endpoint">
            <span>Arrivals</span>
            <strong>8,524</strong>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.caption(
        "Network-wide analysis identifies other stations "
        "with substantial recorded trip-flow imbalances."
    )

    col1, col2 = st.columns(2, gap="large")

    with col1:
        st.subheader("Business opportunity")

        st.write(
            "Investigate persistent station imbalances "
            "to support bike redistribution planning "
            "and station availability."
        )

    with col2:
        st.subheader("Recommended action")

        st.write(
            "Identify stations with substantial net inflows "
            "or outflows. Examine hourly and daily patterns "
            "and prioritize recurring imbalances for further "
            "operational investigation."
        )

    with st.expander("Validation required before implementation"):
        st.markdown("""
        Compare observed trip flows with:

        - Station capacity
        - Bike inventory
        - Rebalancing activity
        - Real-time availability

        **Data limitation:** The dataset contains unequal
        coverage of starting and ending station IDs.
        Recorded trip imbalances should therefore not
        be interpreted as confirmed bike inventory changes.
        """)

    st.divider()

    st.caption(
        "These recommendations represent evidence-informed "
        "opportunities for further investigation, rather "
        "than validated operational decisions."
    )

