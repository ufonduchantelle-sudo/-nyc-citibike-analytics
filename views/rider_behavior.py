import streamlit as st
import pandas as pd
import plotly.express as px
import streamlit.components.v1 as components
from pathlib import Path
from data_loader import load_data


def render():
    df = load_data()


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

