
import streamlit as st

from theme import apply_theme

from navigation import (
    render_header,
    render_footer,
    render_page_navigation
)

from views import (
    home,
    overview,
    rider_behavior,
    station_explorer,
    geospatial,
    statistical_insights,
    business_insights,
    methodology
)


# APPLICATION CONFIGURATION

st.set_page_config(
    page_title="Citi Bike Analytics Explorer",
    page_icon="🚲",
    layout="wide",
    initial_sidebar_state="collapsed"
)

apply_theme()


# HOMEPAGE WRAPPER

def render_home():
    home.render(pages)


# PAGE REGISTRY

pages = {
    "Home": st.Page(
        render_home,
        title="Home",
        default=True
    ),

    "Overview": st.Page(
        overview.render,
        title="Overview",
        url_path="overview"
    ),

    "Rider Behavior": st.Page(
        rider_behavior.render,
        title="Rider Behavior",
        url_path="riders"
    ),

    "Station Explorer": st.Page(
        station_explorer.render,
        title="Station Explorer",
        url_path="stations"
    ),

    "Geospatial Analysis": st.Page(
        geospatial.render,
        title="Geospatial Analysis",
        url_path="geospatial"
    ),

    "Statistical Insights": st.Page(
        statistical_insights.render,
        title="Statistical Insights",
        url_path="statistics"
    ),

    "Business Insights": st.Page(
        business_insights.render,
        title="Business Insights",
        url_path="business"
    ),

    "Methodology": st.Page(
        methodology.render,
        title="Methodology",
        url_path="methodology"
    )
}


# APPLICATION ROUTING

selected_page = st.navigation(
    list(pages.values()),
    position="hidden"
)

current_page = selected_page.title


# SHARED WEBSITE HEADER

render_header(pages, current_page)



# ANALYTICAL WORKSPACE NAVIGATION

research_tabs = {
    "Overview": "Overview",
    "Rider Behavior": "Riders",
    "Station Explorer": "Stations",
    "Geospatial Analysis": "Geospatial",
    "Statistical Insights": "Statistics",
    "Business Insights": "Business"
}

if current_page in research_tabs:

    with st.container(key="research_tabs"):

        st.html("""
        <div class="research-nav-heading">
            MOBILITY RESEARCH / EXPLORE
        </div>
        """)

        columns = st.columns(
            len(research_tabs),
            gap="small"
        )

        for index, (column, (name, label)) in enumerate(
            zip(columns, research_tabs.items()),
            start=1
        ):

            state = (
                "active" if current_page == name
                else "inactive"
            )

            with column:

                with st.container(
                    key=f"research_tab_{index}_{state}"
                ):

                    st.html(f"""
                    <div class="research-tab-number">
                        {index:02d}
                    </div>
                    """)

                    st.page_link(
                        pages[name],
                        label=label
                    )



# RENDER SELECTED PAGE

if current_page == "Home":
    selected_page.run()

else:
    with st.container(key="analytics_workspace"):
        selected_page.run()

with st.container(key="page_navigation"):
    render_page_navigation(pages, current_page)

render_footer()
