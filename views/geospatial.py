import streamlit as st
import pandas as pd
import plotly.express as px
import streamlit.components.v1 as components
from pathlib import Path


def render():

    st.header("Mapping urban mobility")

    st.caption(
        "A spatial perspective on station activity, "
        "ridership concentration and hourly demand "
        "across New York City."
    )

    map_options = {
        "Pickup vs. Drop-off Hotspots":
            "start_vs_end_heatmap.html",
        "Station Activity Map":
            "interactive_station_clusters.html",
        "Animated Hourly Heatmap":
            "hourly_animated_heatmap.html"
    }

    map_descriptions = {
        "Pickup vs. Drop-off Hotspots":
            "Explore the geographic concentration of trip "
            "departures and arrivals. Use the map's layer "
            "controls to compare pickup and drop-off demand.",

        "Station Activity Map":
            "Explore individual stations across the network. "
            "Zoom in to reveal station markers and select "
            "a station to examine its recorded activity.",

        "Animated Hourly Heatmap":
            "Explore how geographic ridership demand "
            "changes throughout the day using the "
            "interactive animation controls."
    }

    selected_map = st.radio(
        "Spatial perspective",
        options=list(map_options.keys()),
        horizontal=True
    )

    st.divider()

    st.subheader(selected_map)

    st.caption(map_descriptions[selected_map])

    map_path = (
        Path(__file__).resolve().parent.parent
        / "maps"
        / map_options[selected_map]
    )

    if map_path.exists():

        map_html = map_path.read_text(
            encoding="utf-8"
        )

        components.html(
            map_html,
            height=650,
            scrolling=False
        )

    else:
        st.error(
            f"Map file not found: {map_path.name}"
        )

    st.caption(
        "Source: Citi Bike trip records | "
        "September 2026"
    )

