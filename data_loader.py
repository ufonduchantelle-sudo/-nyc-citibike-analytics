from pathlib import Path

import pandas as pd
import streamlit as st


ROOT = Path(__file__).resolve().parent


@st.cache_data(show_spinner=False, max_entries=1)
def load_data():
    data_path = (
        ROOT
        / "data"
        / "citibike_optimized.parquet"
    )

    return pd.read_parquet(data_path)