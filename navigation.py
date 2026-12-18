
import streamlit as st



def render_header(pages, current_page):

    research_pages = [
        "Overview",
        "Rider Behavior",
        "Station Explorer",
        "Geospatial Analysis",
        "Statistical Insights",
        "Business Insights"
    ]

    home_state = (
        "active" if current_page == "Home" else "inactive"
    )

    explore_state = (
        "active" if current_page in research_pages
        else "inactive"
    )

    methods_state = (
        "active" if current_page == "Methodology"
        else "inactive"
    )

    with st.container(key="site_header"):

        brand, nav = st.columns(
            [1.6, 1],
            vertical_alignment="center"
        )

        with brand:

            st.html("""
            <a href="./" target="_self" class="brand-link">
                <div class="sidebar-brand">
                    <div class="brand-name">citi<span>bike</span></div>
                    <div class="brand-subtitle">
                        MOBILITY RESEARCH
                    </div>
                </div>
            </a>
            """)

        with nav:

            home, explore, methods = st.columns(
                [1, 1.15, 1.5],
                gap="small",
                vertical_alignment="center"
            )

            with home:
                with st.container(key=f"primary_home_{home_state}"):
                    st.page_link(
                        pages["Home"],
                        label="Home"
                    )

            with explore:
                with st.container(key=f"primary_explore_{explore_state}"):
                    with st.popover("Explore", width="stretch"):

                        for name in research_pages:
                            st.page_link(
                                pages[name],
                                label=name
                            )

            with methods:
                with st.container(key=f"primary_methods_{methods_state}"):
                    st.page_link(
                        pages["Methodology"],
                        label="Methodology"
                    )

    if current_page != "Home":

        section = (
            "Research" if current_page in research_pages
            else "About the research"
        )

        st.html(f"""
        <div class="breadcrumb">
            Home / {section} / <strong>{current_page}</strong>
        </div>
        """)



def render_footer():

    st.markdown("""
    <footer class="site-footer">
        <div>
            <div class="footer-title">
                Citi Bike Analytics Explorer
            </div>
            <div class="footer-credit">
                Designed and developed by Chantelle Ufondu
            </div>

            <div class="footer-credit">
                Independent academic research project.
                Not affiliated with or endorsed by Citi Bike or Lyft.
            </div>
        </div>
        <a href="https://github.com/ufonduchantelle-sudo/-nyc-citibike-analytics"
           target="_blank"
           rel="noopener noreferrer">
            View source &#8599;
        </a>
    </footer>
    """, unsafe_allow_html=True)


def render_page_navigation(pages, current_page):

    order = [
        "Home",
        "Overview",
        "Rider Behavior",
        "Station Explorer",
        "Geospatial Analysis",
        "Statistical Insights",
        "Business Insights",
        "Methodology"
    ]

    if current_page not in order or current_page == "Home":
        return

    index = order.index(current_page)

    st.divider()

    previous, following = st.columns(2)

    with previous:
        if index > 0:
            name = order[index - 1]

            st.page_link(
                pages[name],
                label=f"← {name}"
            )

    with following:
        if index < len(order) - 1:
            name = order[index + 1]

            st.page_link(
                pages[name],
                label=f"{name} →"
            )
