# NYC Citi Bike Analytics Explorer

### A City in Motion — Urban Mobility, Statistical Research & Business Intelligence

An end-to-end business analytics and urban mobility research project examining **982,319 NYC Citi Bike trips from September 2026** to uncover patterns in rider behavior, bicycle utilization, station activity, and transportation demand.

Built with Python and Streamlit, the project combines interactive visualizations, geospatial analysis, statistical modeling, and business intelligence within a custom-designed research website.

## Explore the Live Application

**[Launch the NYC Citi Bike Analytics Explorer](https://nyccitibike-explorer.streamlit.app)**

## Research at a Glance

| Metric | Value |
|---|---:|
| Journeys analyzed | 982,319 |
| Unique departure stations | 2,361 |
| Average trip duration | 12.5 minutes |
| Member trips | 816,150 |
| Casual trips | 166,169 |
| Electric bike trips | 712,410 |
| Classic bike trips | 269,909 |

## Project Objectives

- Explore ridership patterns across membership categories, bike types, and times of day.
- Identify geographic concentrations of trip activity and station-level flow imbalances.
- Apply statistical methods to evaluate differences and associations in rider behavior.
- Translate analytical findings into evidence-based business opportunities.
- Develop an accessible, interactive research application supported by an optimized data architecture.

## Interactive Research Application

The application features eight interconnected pages:

1. **Home:** Editorial introduction, research highlights, and interactive research directory.
2. **Overview:** Key ridership metrics, busiest stations, and network-wide trip flows.
3. **Rider Behavior:** Membership composition, trip durations, and hourly demand.
4. **Station Explorer:** Station-specific rider composition, hourly activity, and daily trip flows.
5. **Geospatial Analysis:** Interactive station maps, pickup/drop-off heatmaps, and animated hourly demand.
6. **Statistical Insights:** Four hypothesis-driven statistical investigations.
7. **Business Insights:** Evidence-based opportunities for customer segmentation, fleet allocation, and station operations.
8. **Methodology:** Data preparation, analytical techniques, engineering decisions, and study limitations.

## Key Statistical Findings

| Analysis | Finding |
|---|---|
| Trip duration | Casual trips averaged **5.37 minutes longer** than member trips (95% CI: 5.24–5.50 minutes). |
| Time-of-day behavior | Rider type and trip start time were associated, although the relationship was weak (Cramér's V = 0.090). |
| Electric-bike utilization | Electric bikes accounted for **77.62% of casual trips** versus **71.49% of member trips**. |
| Rider × bike interaction | The relationship between bike type and trip duration differed by rider category. The interaction remained statistically significant after trimming the longest 1% of trips. |

All four statistical investigations produced p-values below 0.001. Findings are interpreted alongside effect sizes, practical significance, and study limitations.

### Statistical Methods

- Welch's independent-samples t-test
- Confidence interval estimation
- Cohen's d effect size
- Chi-square test of independence
- Cramér's V
- Two-proportion z-test
- Two-way analysis of variance (ANOVA)
- Regression with HC3 heteroskedasticity-robust standard errors
- Sensitivity analysis

## Business Implications

### Customer Segmentation

Differences in trip duration and bike utilization suggest opportunities to investigate rider needs, membership offerings, and pricing strategies.

### Fleet Allocation

Temporal and bike-type utilization patterns may inform further investigation into fleet composition and station availability.

### Station Operations

Differences between recorded trip starts and ends can help identify stations for additional operational analysis.

These recommendations are exploratory and require validation using additional customer, pricing, availability, and operational data.

## Data Engineering & Application Optimization

The application was redesigned to improve maintainability, reduce data storage and memory requirements, and support a cohesive research experience.

| Optimization | Before | After | Reduction |
|---|---:|---:|---:|
| DataFrame memory footprint | 231.57 MB | 88.21 MB | 61.9% |
| Parquet file size | 47.13 MB | 32.78 MB | 30.4% |
| Photography asset size | 22.51 MB | 1.64 MB | 92.7% |

### Engineering Improvements

- Optimized Apache Parquet storage with Zstandard compression.
- Memory-efficient categorical data types.
- Precomputed temporal features.
- Cached dataset loading.
- Modular, eight-page application architecture.
- Compressed WebP photography and web-specific image assets.
- Centralized visualization theme and custom CSS design system.
- Shared navigation and application components.

All 982,319 records were retained during the Parquet optimization process.

The reported reductions represent measured data and asset sizes, rather than end-to-end application performance benchmarks.

## Technical Stack

| Category | Technologies |
|---|---|
| Programming | Python |
| Data processing | Pandas, NumPy |
| Statistical analysis | SciPy, Statsmodels |
| Visualization | Plotly |
| Application development | Streamlit |
| Geospatial visualization | HTML-based interactive maps |
| Data storage | Apache Parquet, PyArrow |
| Interface design | HTML, CSS |
| Image optimization | Pillow, WebP |
| Version control | Git, GitHub |

## Application Architecture

```text
app.py
navigation.py
theme.py
data_loader.py
analysis.py
prepare_data.py
requirements.txt

views/
    home.py
    overview.py
    rider_behavior.py
    station_explorer.py
    geospatial.py
    statistical_insights.py
    business_insights.py
    methodology.py

assets/
    styles.css
    analytics.css
    website.css
    images/

data/
    citibike_optimized.parquet

.streamlit/
    config.toml
```

## Running the Project Locally

Clone the repository and navigate to the project directory.

Install the dependencies:

```bash
pip install -r requirements.txt
```

Launch the research application:

```bash
streamlit run app.py
```

Run the statistical analysis separately:

```bash
python analysis.py
```

The interactive application uses the optimized dataset stored in `data/citibike_optimized.parquet`.

## Study Limitations

This project uses observational trip-level data and does not establish causal relationships. Individual riders may contribute multiple trips, and rider-level independence cannot be fully verified.

Recorded station trip flows do not represent actual bicycle inventory changes. Pricing, weather, station availability, and operator redistribution were not directly modeled.

Statistical significance should not be interpreted as equivalent to operational importance.

## Future Development

Potential extensions include:

- Incorporating weather and station availability data.
- Analyzing repeated patterns across multiple months.
- Developing predictive models for station-level demand.
- Further application performance benchmarking.

## Photography Acknowledgments

Photography featured throughout the research website is credited to the following photographers:

**Unsplash**
- Scott Wyden Kivowitz
- Jay Joshi
- Chris Hardy
- Taylor Rooney

**Pexels**
- Jer Rey
- Diogo Miranda
- Allen Boguslavsky
- Mr Whitington

## Author

**Chantelle Ufondu**

Designed and developed as an independent business analytics portfolio project, combining statistical research, data engineering, application development, and business strategy.

---

*This is an independent research project and is not affiliated with or endorsed by Citi Bike or Lyft.*