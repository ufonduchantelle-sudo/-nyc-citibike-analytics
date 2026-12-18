import streamlit as st
import pandas as pd
import plotly.express as px
import streamlit.components.v1 as components
from pathlib import Path
from data_loader import load_data


def render():
    df = load_data()

    st.header("Ridership Overview")

    # Key performance indicators
    total_trips = len(df)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Total Trips", f"{total_trips:,}")

    with col2:
        st.metric(
            "Unique Start Stations",
            f"{df['Start Station Name'].nunique():,}"
        )

    with col3:
        st.metric(
            "Average Trip Duration",
            f"{df['Trip Duration (Mins)'].mean():.1f} min"
        )



    st.divider()

    st.header("Where demand is concentrated")

    st.caption(
        "The ten busiest departure stations across "
        "New York City's Citi Bike network."
    )

    top_stations = (
        df["Start Station Name"]
        .dropna()
        .value_counts()
        .head(10)
        .reset_index()
    )

    top_stations.columns = ["Station", "Total Starts"]

    fig_stations = px.bar(
        top_stations,
        x="Total Starts",
        y="Station",
        orientation="h",
        text="Total Starts",
        labels={
            "Total Starts": "Trip departures",
            "Station": ""
        },
        template="citibike"
    )

    fig_stations.update_traces(
        marker_color="#0065B3",
        marker_line_width=0,
        texttemplate="%{x:,.0f}",
        textposition="outside",
        textfont=dict(size=12, color="#003B70"),
        cliponaxis=False,
        hovertemplate=(
            "%{y}<br>"
            "Departures: %{x:,}"
            "<extra></extra>"
        )
    )

    fig_stations.update_layout(
        height=540,
        bargap=0.48,
        showlegend=False,
        margin=dict(l=20, r=80, t=30, b=50),
        yaxis=dict(
            autorange="reversed",
            showgrid=False,
            title=None,
            ticklabelstandoff=12,
            tickfont=dict(size=13),
            automargin=True
        ),
        xaxis=dict(
            showgrid=True,
            gridcolor="#EDF2F7",
            tickformat=",",
            ticklabelstandoff=8,
            range=[
                0,
                top_stations["Total Starts"].max() * 1.20
            ]
        )
    )

    st.plotly_chart(
        fig_stations,
        width="stretch",
        theme=None,
        key="top_start_stations"
    )

    st.divider()

    # Network-Wide Station Flow Analysis

    st.header("How bikes move across the network")

    st.caption(
        "Comparing recorded arrivals and departures "
        "to identify directional station imbalances."
    )

    network_starts = df["Start Station Name"].value_counts()
    network_ends = df["End Station Name"].value_counts()

    station_flow = pd.DataFrame({
        "Trip Starts": network_starts,
        "Trip Ends": network_ends
    }).fillna(0)

    station_flow["Net Inflow"] = (
        station_flow["Trip Ends"]
        - station_flow["Trip Starts"]
    )

    station_flow = station_flow.reset_index()
    station_flow.columns = [
        "Station",
        "Trip Starts",
        "Trip Ends",
        "Net Inflow"
    ]

    col1, col2 = st.columns([2, 1])

    with col1:
        flow_view = st.radio(
            "Station flow",
            ["Net Inflow", "Net Outflow"],
            horizontal=True
        )

    with col2:
        top_n = st.selectbox(
            "Stations displayed",
            [5, 10, 15, 20],
            index=0
        )

    if flow_view == "Net Inflow":
        filtered_stations = station_flow.nlargest(
            top_n, "Net Inflow"
        )
        chart_color = "#0065B3"
    else:
        filtered_stations = station_flow.nsmallest(
            top_n, "Net Inflow"
        )
        chart_color = "#ED1C24"

    fig_imbalance = px.bar(
        filtered_stations,
        x="Net Inflow",
        y="Station",
        orientation="h",
        text="Net Inflow",
        color_discrete_sequence=[chart_color],
        hover_data={
            "Trip Starts": ":,",
            "Trip Ends": ":,",
            "Net Inflow": ":,"
        },
        labels={
            "Net Inflow": "Net trip flow (arrivals − departures)",
            "Station": ""
        },
        template="citibike"
    )

    fig_imbalance.update_traces(
        texttemplate="%{x:+,.0f}",
        textposition="outside",
        textfont=dict(size=12, color="#003B70"),
        cliponaxis=False,
        marker_line_width=0
    )

    extent = max(
        filtered_stations["Net Inflow"].abs().max(),
        1
    ) * 1.20

    fig_imbalance.update_layout(
        height=max(350, top_n * 46 + 100),
        bargap=0.48,
        showlegend=False,
        margin=dict(l=20, r=80, t=30, b=50),
        yaxis=dict(
            autorange="reversed",
            showgrid=False,
            title=None,
            ticklabelstandoff=12,
            tickfont=dict(size=13),
            automargin=True,
            side="left"
        ),
        xaxis=dict(
            range=[0, extent] if flow_view == "Net Inflow"
            else [-extent, 0],
            tickformat=",",
            ticklabelstandoff=8,
            gridcolor="#EDF2F7"
        )
    )

    st.plotly_chart(
        fig_imbalance,
        width="stretch",
        theme=None,
        key="network_station_imbalance"
    )

    st.caption(
        "Positive values indicate more recorded trip arrivals "
        "than departures. Negative values indicate more departures "
        "than arrivals. Net trip flow does not represent actual "
        "bike inventory or account for operator redistribution."
    )
    # Collapsible dataset preview
    with st.expander("Explore underlying dataset"):
        st.dataframe(
            df.head(10).drop(
                columns=["Hour", "End Hour"],
                errors="ignore"
            ),
            width="stretch",
            hide_index=True
        )

