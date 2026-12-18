import streamlit as st
import pandas as pd
import plotly.express as px
import streamlit.components.v1 as components
from pathlib import Path
from data_loader import load_data


def render():
    df = load_data()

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

