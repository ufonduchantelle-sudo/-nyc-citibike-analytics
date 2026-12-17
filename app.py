
import streamlit as st
import pandas as pd
import plotly.express as px
import streamlit.components.v1 as components
from pathlib import Path
from theme import apply_theme

st.set_page_config(
    page_title="Citi Bike Analytics Explorer",
    page_icon="🚲",
    layout="wide"
)
apply_theme()

# Load optimized dataset
@st.cache_data(show_spinner=False, max_entries=1)
def load_data():
    data_path = (
        Path(__file__).resolve().parent
        / "data"
        / "citibike_optimized.parquet"
    )

    return pd.read_parquet(data_path)


df = load_data()


# Dashboard navigation
with st.sidebar:
    st.markdown("""
        <div class="sidebar-brand">
            <div class="brand-name">citi<span>bike</span></div>
            <div class="brand-subtitle">MOBILITY RESEARCH</div>
        </div>
    """, unsafe_allow_html=True)

    st.divider()

    page = st.radio(
        "Navigation",
        [
            "Overview",
            "Rider Behavior",
            "Station Explorer",
            "Geospatial Analysis",
            "Statistical Insights",
            "Business Insights",
            "Methodology"
        ],
        label_visibility="collapsed"
    )

    st.divider()

    st.markdown("""
        <div class="sidebar-footer">
            URBAN MOBILITY ANALYTICS<br>
            September 2026<br><br>
            By Chantelle Ufondu
        </div>
    """, unsafe_allow_html=True)


# Dashboard header
st.markdown("""
    <div class="dashboard-header">
        <div class="eyebrow">
            NEW YORK CITY / SEPTEMBER 2026
        </div>
        <h1>Citi Bike Analytics Explorer</h1>
        <p>
            Exploring ridership, station demand and
            the dynamics of urban mobility.
        </p>
        <div class="header-accent"></div>
    </div>
""", unsafe_allow_html=True)



if page == "Overview":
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



# Rider Behavior
if page == "Rider Behavior":

    st.header("The rhythm of New York City")

    st.caption(
        "Exploring how riding patterns vary throughout "
        "the day and across customer segments."
    )

    rider_filter = st.selectbox(
        "Rider segment",
        options=["All Riders", "member", "casual"],
        format_func=lambda x: {
            "All Riders": "All riders",
            "member": "Members",
            "casual": "Casual riders"
        }[x]
    )

    if rider_filter == "All Riders":
        filtered_df = df
    else:
        filtered_df = df[
            df["Member Casual"] == rider_filter
        ]

    hourly_comparison = (
        filtered_df.groupby(
            ["Hour", "Member Casual"],
            observed=True
        )
        .size()
        .reset_index(name="Total Trips")
    )

    rider_colors = {
        "member": "#0065B3",
        "casual": "#65B5E8"
    }

    fig_hourly = px.line(
        hourly_comparison,
        x="Hour",
        y="Total Trips",
        color="Member Casual",
        color_discrete_map=rider_colors,
        category_orders={
            "Member Casual": ["member", "casual"]
        },
        labels={
            "Hour": "Hour of day",
            "Total Trips": "Trip departures",
            "Member Casual": "Rider segment"
        },
        template="citibike"
    )

    fig_hourly.update_traces(
        line=dict(width=3),
        hovertemplate="%{y:,} trips<extra></extra>"
    )

    fig_hourly.for_each_trace(
        lambda trace: trace.update(
            name={
                "member": "Members",
                "casual": "Casual riders"
            }.get(trace.name, trace.name)
        )
    )

    fig_hourly.update_layout(
        height=390,
        margin=dict(l=10, r=20, t=40, b=40),
        xaxis=dict(
            tickmode="array",
            tickvals=list(range(0, 24, 3)),
            ticktext=[
                "12 AM", "3 AM", "6 AM", "9 AM",
                "12 PM", "3 PM", "6 PM", "9 PM"
            ],
            range=[0, 23],
            showgrid=False
        ),
        yaxis=dict(
            tickformat=",",
            rangemode="tozero"
        ),
        legend=dict(
            orientation="h",
            y=1.10,
            x=0,
            title_text=""
        ),
        hovermode="x unified"
    )

    st.plotly_chart(
        fig_hourly,
        width="stretch",
        theme=None,
        key="hourly_rider_comparison"
    )

    st.divider()

    # Rider segmentation
    st.header("Two distinct riding profiles")

    st.caption(
        "Comparing the composition and average trip "
        "duration of members and casual riders."
    )

    rider_counts = (
        df["Member Casual"]
        .value_counts()
        .reset_index()
    )

    rider_counts.columns = [
        "Rider Type", "Total Trips"
    ]

    member_share = (
        df["Member Casual"].eq("member").mean()
    )

    fig = px.pie(
        rider_counts,
        names="Rider Type",
        values="Total Trips",
        hole=0.72,
        color="Rider Type",
        color_discrete_map=rider_colors,
        template="citibike"
    )

    fig.update_traces(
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

    fig.update_layout(
        height=330,
        margin=dict(l=15, r=15, t=15, b=40),
        legend=dict(
            orientation="h",
            x=0.5,
            xanchor="center",
            y=-0.05,
            title_text=""
        ),
        annotations=[
            dict(
                text=f"<b>{member_share:.1%}</b>",
                x=0.5,
                y=0.54,
                font=dict(size=30, color="#003B70"),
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

    # Average trip duration
    duration_by_rider = (
        df.groupby(
            "Member Casual",
            observed=True
        )["Trip Duration (Mins)"]
        .mean()
        .reset_index()
    )

    fig_duration = px.bar(
        duration_by_rider,
        x="Member Casual",
        y="Trip Duration (Mins)",
        color="Member Casual",
        color_discrete_map=rider_colors,
        category_orders={
            "Member Casual": ["member", "casual"]
        },
        text_auto=".1f",
        labels={
            "Member Casual": "",
            "Trip Duration (Mins)": "Minutes"
        },
        template="citibike"
    )

    fig_duration.update_traces(
        textposition="outside",
        texttemplate="%{y:.1f} min",
        textfont=dict(size=14, color="#003B70"),
        cliponaxis=False,
        marker_line_width=0,
        hovertemplate=(
            "%{x}<br>"
            "Average duration: %{y:.2f} min"
            "<extra></extra>"
        )
    )

    fig_duration.update_layout(
        height=330,
        showlegend=False,
        bargap=0.55,
        margin=dict(l=15, r=15, t=15, b=40),
        xaxis=dict(
            tickmode="array",
            tickvals=["member", "casual"],
            ticktext=["Members", "Casual riders"]
        ),
        yaxis=dict(
            range=[
                0,
                duration_by_rider[
                    "Trip Duration (Mins)"
                ].max() * 1.25
            ],
            gridcolor="#EDF2F7"
        )
    )

    col1, col2 = st.columns(2, gap="large")

    with col1:
        st.subheader("Ridership composition")

        st.plotly_chart(
            fig,
            width="stretch",
            theme=None,
            key="rider_breakdown"
        )

    with col2:
        st.subheader("Average trip duration")

        st.plotly_chart(
            fig_duration,
            width="stretch",
            theme=None,
            key="trip_duration"
        )


# Station & Network Intelligence
if page == "Overview":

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
        height=460,
        bargap=0.35,
        showlegend=False,
        margin=dict(l=10, r=65, t=15, b=40),
        yaxis=dict(
            autorange="reversed",
            showgrid=False,
            title=None
        ),
        xaxis=dict(
            showgrid=True,
            gridcolor="#EDF2F7",
            tickformat=",",
            range=[0, top_stations["Total Starts"].max() * 1.17]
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
        height=max(300, top_n * 38 + 90),
        bargap=0.35,
        showlegend=False,
        margin=dict(l=10, r=65, t=15, b=40),
        yaxis=dict(
            autorange="reversed",
            showgrid=False,
            title=None
        ),
        xaxis=dict(
            range=[0, extent] if flow_view == "Net Inflow"
            else [-extent, 0],
            tickformat=",",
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



# Station Explorer
if page == "Station Explorer":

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




# Interactive Geospatial Analysis
if page == "Geospatial Analysis":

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
        Path(__file__).resolve().parent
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



elif page == "Statistical Insights":
    st.header("Beyond descriptive analytics")
    st.caption(
        "Hypothesis testing and statistical modeling of "
        "Citi Bike rider behavior and bike utilization."
    )
    rider_colors = {
        "Member": "#0065B3",
        "Casual": "#65B5E8"
    }

    bike_colors = {
        "electric bike": "#0065B3",
        "classic bike": "#8BA4B8"
    }

    time_colors = {
        "Morning": "#65B5E8",
        "Midday": "#0065B3",
        "Evening": "#003B70",
        "Night": "#64748B"
    }
    
    # 1. Trip Duration Analysis
    st.header("1. Trip Duration by Rider Type")

    st.write(
        "Do casual riders and members differ in their "
        "average trip duration?"
    )

    duration_summary = (
        df.groupby("Member Casual")["Trip Duration (Mins)"]
        .mean()
        .reset_index()
    )

    duration_summary["Member Casual"] = (
        duration_summary["Member Casual"].str.title()
    )


    fig = px.bar(
        duration_summary,
        x="Member Casual",
        y="Trip Duration (Mins)",
        color="Member Casual",
        color_discrete_map=rider_colors,
        category_orders={
            "Member Casual": ["Member", "Casual"]
        },
        text="Trip Duration (Mins)",
        labels={
            "Member Casual": "",
            "Trip Duration (Mins)": "Average duration (minutes)"
        },
        template="citibike"
    )

    fig.update_traces(
        texttemplate="%{text:.2f} min",
        textposition="outside",
        textfont=dict(size=14, color="#003B70"),
        marker_line_width=0,
        cliponaxis=False
    )

    fig.update_layout(
        height=340,
        showlegend=False,
        bargap=0.60,
        margin=dict(l=10, r=15, t=20, b=30),
        yaxis_range=[
            0,
            duration_summary["Trip Duration (Mins)"].max() * 1.25
        ]
    )

    st.plotly_chart(
        fig,
        width="stretch",
        theme=None,
        key="stats_duration"
    )


    col1, col2, col3 = st.columns(3)

    col1.metric("Mean Difference", "5.37 min")
    col2.metric("95% Confidence Interval", "5.24–5.50 min")
    col3.metric("Cohen's d", "0.33")

    st.markdown(
        """
        **Statistical finding:** Casual trips average approximately
        5.37 minutes longer than member trips (Welch's t-test,
        p < 0.001).

        **Interpretation:** Although the difference is statistically
        significant, Cohen's d = 0.33 indicates a relatively modest
        standardized effect.

        **Business implication:** Differences in trip duration may
        be relevant to rider segmentation, pricing, and fleet
        utilization, but further analysis would be needed before
        making operational recommendations.
        """
    )

    st.divider()

    # 2. Rider Type vs. Time of Day
    st.header("2. Rider Type and Time of Day")

    st.write(
        "Is the time of day a trip begins associated "
        "with rider type?"
    )

    # Create time-of-day categories
    hour = df["Hour"]

    time_period = pd.cut(
        hour,
        bins=[-1, 4, 9, 15, 20, 23],
        labels=["Night", "Morning", "Midday", "Evening", "Late Night"]
    )

    # Combine nighttime periods
    time_period = time_period.astype(str).replace(
        {"Late Night": "Night"}
    )

    time_table = pd.crosstab(
        df["Member Casual"],
        time_period,
        normalize="index"
    ) * 100

    time_table = time_table.reindex(
        columns=["Morning", "Midday", "Evening", "Night"]
    )

    time_chart = time_table.reset_index().melt(
        id_vars="Member Casual",
        var_name="Time of Day",
        value_name="Percentage"
    )

    time_chart["Member Casual"] = (
        time_chart["Member Casual"].str.title()
    )


    fig_time = px.bar(
        time_chart,
        x="Member Casual",
        y="Percentage",
        color="Time of Day",
        color_discrete_map=time_colors,
        barmode="stack",
        text="Percentage",
        category_orders={
            "Member Casual": ["Member", "Casual"],
            "Time of Day": [
                "Morning", "Midday", "Evening", "Night"
            ]
        },
        labels={
            "Member Casual": "",
            "Percentage": "Share of trips (%)"
        },
        template="citibike"
    )

    fig_time.update_traces(
        texttemplate="%{text:.1f}%",
        textposition="inside",
        marker_line_width=0
    )

    fig_time.update_layout(
        height=350,
        bargap=0.55,
        yaxis_range=[0, 100],
        margin=dict(l=10, r=15, t=45, b=30),
        legend=dict(
            orientation="h",
            y=1.12,
            x=0,
            title_text=""
        )
    )

    st.plotly_chart(
        fig_time,
        width="stretch",
        theme=None,
        key="stats_time"
    )


    col1, col2, col3 = st.columns(3)

    col1.metric("Chi-Square Statistic", "7,901.11")
    col2.metric("P-value", "< 0.001")
    col3.metric("Cramér's V", "0.090")

    st.markdown(
        """
        **Statistical finding:** Rider type and trip start
        time are associated (chi-square test, p < 0.001).

        **Interpretation:** The association is weak
        (Cramér's V = 0.090). Members have a higher share
        of morning trips (21.3% vs. 12.9%), while casual
        riders have higher shares during midday and nighttime.

        **Business implication:** These patterns may help
        inform time-specific fleet planning and customer
        segmentation. However, trip purpose cannot be
        determined from start time alone.
        """
    )

    st.divider()

    # 3. Electric-Bike Usage by Rider Type
    st.header("3. Electric-Bike Usage by Rider Type")

    st.write(
        "Does the proportion of electric-bike trips "
        "differ between casual riders and members?"
    )

    bike_usage = pd.crosstab(
        df["Member Casual"],
        df["Rideable Type"],
        normalize="index"
    ) * 100

    bike_chart = bike_usage.reset_index().melt(
        id_vars="Member Casual",
        var_name="Bike Type",
        value_name="Percentage"
    )

    bike_chart["Member Casual"] = (
        bike_chart["Member Casual"].str.title()
    )


    fig_bike = px.bar(
        bike_chart,
        x="Member Casual",
        y="Percentage",
        color="Bike Type",
        color_discrete_map=bike_colors,
        barmode="stack",
        text="Percentage",
        category_orders={
            "Member Casual": ["Member", "Casual"],
            "Bike Type": ["electric bike", "classic bike"]
        },
        labels={
            "Member Casual": "",
            "Percentage": "Share of trips (%)"
        },
        template="citibike"
    )

    fig_bike.update_traces(
        texttemplate="%{text:.1f}%",
        textposition="inside",
        marker_line_width=0
    )

    fig_bike.update_layout(
        height=350,
        bargap=0.55,
        yaxis_range=[0, 100],
        margin=dict(l=10, r=15, t=45, b=30),
        legend=dict(
            orientation="h",
            y=1.12,
            x=0,
            title_text=""
        )
    )

    st.plotly_chart(
        fig_bike,
        width="stretch",
        theme=None,
        key="stats_bike"
    )


    col1, col2, col3 = st.columns(3)

    col1.metric("Casual Electric-Bike Share", "77.62%")
    col2.metric("Member Electric-Bike Share", "71.49%")
    col3.metric("Difference", "+6.14 pp")

    st.markdown(
        """
        **Statistical finding:** Casual trips have a
        significantly higher electric-bike share than
        member trips (two-proportion z-test,
        z = 51.07, p < 0.001).

        **Interpretation:** Electric bikes account for
        most trips in both rider categories, but their
        share is approximately 6.14 percentage points
        higher among casual riders.

        **Business implication:** Differences in bike
        utilization could inform fleet allocation and
        customer segmentation. However, observed usage
        does not necessarily establish rider preference,
        since bike availability and pricing may influence
        selection.
        """
    )

    st.divider()

    # 4. Rider Type x Bike Type Interaction
    st.header("4. Rider Type × Bike Type Interaction")

    st.write(
        "Does the relationship between bike type and trip "
        "duration differ between casual riders and members?"
    )

    # Calculate average trip durations for each group
    interaction_data = (
        df.groupby(
            ["Member Casual", "Rideable Type"]
        )["Trip Duration (Mins)"]
        .mean()
        .reset_index()
    )

    interaction_data["Member Casual"] = (
        interaction_data["Member Casual"].str.title()
    )

    interaction_data["Rideable Type"] = (
        interaction_data["Rideable Type"].str.title()
    )


    fig_interaction = px.line(
        interaction_data,
        x="Rideable Type",
        y="Trip Duration (Mins)",
        color="Member Casual",
        color_discrete_map=rider_colors,
        markers=True,
        category_orders={
            "Rideable Type": [
                "Classic Bike",
                "Electric Bike"
            ],
            "Member Casual": ["Member", "Casual"]
        },
        labels={
            "Rideable Type": "",
            "Trip Duration (Mins)": "Average duration (minutes)",
            "Member Casual": "Rider Type"
        },
        template="citibike"
    )

    fig_interaction.update_traces(
        mode="lines+markers+text",
        texttemplate="%{y:.2f} min",
        textposition="top center",
        textfont=dict(size=13),
        marker=dict(size=10),
        line=dict(width=3),
        cliponaxis=False
    )

    fig_interaction.update_layout(
        height=380,
        yaxis_range=[0, 25],
        margin=dict(l=30, r=30, t=45, b=30),
        xaxis=dict(showgrid=False),
        legend=dict(
            orientation="h",
            y=1.12,
            x=0,
            title_text=""
        )
    )

    st.plotly_chart(
        fig_interaction,
        width="stretch",
        theme=None,
        key="stats_interaction"
    )


    col1, col2, col3 = st.columns(3)

    col1.metric("Original Interaction", "5.10 min")
    col2.metric("Trimmed Interaction", "2.99 min")
    col3.metric("Trimmed 95% CI", "2.86–3.11 min")

    st.markdown(
        """
        **Statistical finding:** The relationship between
        bike type and average trip duration differs
        significantly across rider categories
        (heteroskedasticity-robust regression,
        interaction p < 0.001).

        **Interpretation:** Among casual riders,
        electric-bike trips average approximately
        4.88 minutes shorter than classic-bike trips.
        Among members, electric-bike trips average
        approximately 0.22 minutes longer.

        **Robustness check:** After excluding trips above
        the dataset-wide 99th percentile, the interaction
        coefficient decreased from 5.10 to 2.99 minutes,
        but remained statistically significant
        (95% CI: 2.86–3.11 minutes).

        **Business implication:** Bike utilization patterns
        differ across rider segments. This could inform
        further investigation into trip purpose, pricing,
        and fleet allocation. These associations should
        not be interpreted as causal effects.
        """
    )

    st.divider()




elif page == "Business Insights":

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




# Methodology Page
if page == "Methodology":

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
