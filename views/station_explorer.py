import streamlit as st
import pandas as pd
import plotly.express as px
import streamlit.components.v1 as components
from pathlib import Path
from data_loader import load_data


def render():
    df = load_data()


    st.header("A closer look at the network")

    st.caption(
        "Explore individual stations to understand rider "
        "composition, hourly demand and trip flow."
    )

    station_counts = (
        df["Start Station Name"]
        .dropna()
        .value_counts()
    )

    selected_station = st.selectbox(
        "Explore a station",
        options=sorted(
            station_counts[station_counts > 0].index.tolist()
        )
    )

    # Filter once and reuse throughout the page
    station_starts = df.loc[
        df["Start Station Name"] == selected_station,
        ["Member Casual", "Hour", "Started At"]
    ]

    station_ends = df.loc[
        df["End Station Name"] == selected_station,
        ["End Hour", "Ended At"]
    ]

    total_starts = len(station_starts)
    total_ends = len(station_ends)
    net_flow = total_ends - total_starts

    st.subheader(selected_station)

    # Station performance indicators
    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Trip departures", f"{total_starts:,}")

    with col2:
        st.metric("Trip arrivals", f"{total_ends:,}")

    with col3:
        st.metric("Net trip flow", f"{net_flow:+,}")

    if net_flow > 0:
        st.caption(
            "More recorded trips end here than begin here. "
            "This station may warrant further investigation "
            "for potential rebalancing needs."
        )
    elif net_flow < 0:
        st.caption(
            "More recorded trips begin here than end here. "
            "This station may warrant further investigation "
            "for potential bike availability constraints."
        )
    else:
        st.caption(
            "Recorded trip starts and ends are balanced."
        )

    st.divider()

    # Shared chart settings
    rider_colors = {
        "member": "#0065B3",
        "casual": "#65B5E8"
    }

    hour_axis = dict(
        tickmode="array",
        tickvals=list(range(0, 24, 3)),
        ticktext=[
            "12 AM", "3 AM", "6 AM", "9 AM",
            "12 PM", "3 PM", "6 PM", "9 PM"
        ],
        range=[-0.5, 23.5],
        showgrid=False
    )

    # Rider composition
    station_riders = (
        station_starts["Member Casual"]
        .value_counts()
        .reset_index()
    )

    station_riders.columns = [
        "Rider Type", "Total Trips"
    ]

    station_riders = station_riders[
        station_riders["Total Trips"] > 0
    ]

    member_share = (
        station_starts["Member Casual"]
        .eq("member")
        .mean()
    )

    fig_station_riders = px.pie(
        station_riders,
        names="Rider Type",
        values="Total Trips",
        color="Rider Type",
        color_discrete_map=rider_colors,
        hole=0.72,
        template="citibike"
    )

    fig_station_riders.update_traces(
        textinfo="none",
        marker=dict(
            line=dict(color="#FFFFFF", width=3)
        ),
        hovertemplate=(
            "%{label}<br>"
            "%{value:,} trips<br>"
            "%{percent}"
            "<extra></extra>"
        )
    )

    fig_station_riders.update_layout(
        height=320,
        margin=dict(l=15, r=15, t=15, b=40),
        legend=dict(
            orientation="h",
            x=0.5,
            xanchor="center",
            y=-0.05
        ),
        annotations=[
            dict(
                text=f"<b>{member_share:.1%}</b>",
                x=0.5,
                y=0.54,
                font=dict(size=28, color="#003B70"),
                showarrow=False
            ),
            dict(
                text="Member trips",
                x=0.5,
                y=0.40,
                font=dict(size=12, color="#64748B"),
                showarrow=False
            )
        ]
    )

    # Calculate hourly counts once
    hourly_starts = (
        station_starts.groupby("Hour", observed=True)
        .size()
        .reindex(range(24), fill_value=0)
    )

    hourly_ends = (
        station_ends.groupby("End Hour", observed=True)
        .size()
        .reindex(range(24), fill_value=0)
    )

    hourly_flow = pd.DataFrame({
        "Hour": range(24),
        "Trip Starts": hourly_starts.to_numpy(),
        "Trip Ends": hourly_ends.to_numpy()
    })

    # Hourly departure demand
    fig_station_hourly = px.bar(
        hourly_flow,
        x="Hour",
        y="Trip Starts",
        labels={
            "Hour": "Hour of day",
            "Trip Starts": "Departures"
        },
        template="citibike"
    )

    fig_station_hourly.update_traces(
        marker_color="#0065B3",
        marker_line_width=0,
        hovertemplate=(
            "Hour: %{x}:00<br>"
            "Departures: %{y:,}"
            "<extra></extra>"
        )
    )

    fig_station_hourly.update_layout(
        height=320,
        bargap=0.25,
        xaxis=hour_axis,
        showlegend=False,
        margin=dict(l=10, r=10, t=15, b=40),
        yaxis=dict(
            tickformat=",",
            rangemode="tozero"
        )
    )

    # Display composition and demand side by side
    col1, col2 = st.columns([1, 2], gap="large")

    with col1:
        st.subheader("Rider composition")

        st.plotly_chart(
            fig_station_riders,
            width="stretch",
            theme=None,
            key="station_rider_composition"
        )

    with col2:
        st.subheader("Hourly departure demand")

        st.plotly_chart(
            fig_station_hourly,
            width="stretch",
            theme=None,
            key="station_hourly_demand"
        )

    st.divider()

    # Hourly trip flow
    st.header("Arrivals and departures")

    st.caption(
        "Comparing hourly activity to understand "
        "the direction of station demand."
    )

    fig_flow = px.line(
        hourly_flow,
        x="Hour",
        y=["Trip Starts", "Trip Ends"],
        color_discrete_map={
            "Trip Starts": "#0065B3",
            "Trip Ends": "#65B5E8"
        },
        labels={
            "Hour": "Hour of day",
            "value": "Number of trips",
            "variable": "Trip direction"
        },
        template="citibike"
    )

    fig_flow.update_traces(
        line=dict(width=3),
        hovertemplate="%{y:,} trips<extra></extra>"
    )

    fig_flow.update_layout(
        height=370,
        xaxis=hour_axis,
        hovermode="x unified",
        margin=dict(l=10, r=15, t=40, b=40),
        legend=dict(
            orientation="h",
            x=0,
            y=1.12,
            title_text=""
        ),
        yaxis=dict(
            tickformat=",",
            rangemode="tozero"
        )
    )

    st.plotly_chart(
        fig_flow,
        width="stretch",
        theme=None,
        key="station_hourly_flow"
    )

    st.divider()

    # Daily net trip flow
    st.header("Daily station imbalance")

    st.caption(
        "Positive values represent net arrivals; "
        "negative values represent net departures."
    )

    daily_starts = (
        station_starts.groupby(
            station_starts["Started At"].dt.normalize()
        )
        .size()
        .rename_axis("Date")
    )

    daily_ends = (
        station_ends.groupby(
            station_ends["Ended At"].dt.normalize()
        )
        .size()
        .rename_axis("Date")
    )

    daily_flow = pd.DataFrame({
        "Trip Starts": daily_starts,
        "Trip Ends": daily_ends
    }).fillna(0)

    daily_flow["Net Inflow"] = (
        daily_flow["Trip Ends"]
        - daily_flow["Trip Starts"]
    )

    daily_flow = daily_flow.reset_index()

    fig_daily_flow = px.bar(
        daily_flow,
        x="Date",
        y="Net Inflow",
        hover_data={
            "Trip Starts": ":,.0f",
            "Trip Ends": ":,.0f",
            "Net Inflow": "+,.0f"
        },
        labels={
            "Date": "",
            "Net Inflow": "Net trip flow"
        },
        template="citibike"
    )

    fig_daily_flow.update_traces(
        marker_color=[
            "#0065B3" if value >= 0 else "#ED1C24"
            for value in daily_flow["Net Inflow"]
        ],
        marker_line_width=0
    )

    fig_daily_flow.update_layout(
        height=350,
        bargap=0.25,
        margin=dict(l=10, r=15, t=15, b=40),
        xaxis=dict(
            tickformat="%b %d",
            showgrid=False
        ),
        yaxis=dict(
            zeroline=True,
            zerolinecolor="#94A3B8",
            zerolinewidth=1,
            tickformat=","
        )
    )

    st.plotly_chart(
        fig_daily_flow,
        width="stretch",
        theme=None,
        key="station_daily_flow"
    )

    st.caption(
        "Net trip flow does not represent actual bike "
        "inventory or account for operator redistribution."
    )

