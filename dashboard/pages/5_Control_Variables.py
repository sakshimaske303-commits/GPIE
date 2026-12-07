import streamlit as st
import sys
import os

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.append(PROJECT_ROOT)
from styles import apply_custom_style, PALETTE, embed_html


def render_map(png_name, html_name, height=520):
    # I always show the PNG from my map_*.py scripts. The old HTML maps in outputs/plots use outdated data;
    # current interactive versions are on the Interactive Maps page.
    st.image(os.path.join(PROJECT_ROOT, "outputs", "plots", png_name), width="stretch")

apply_custom_style()

st.markdown("<h1 style='text-align: center;'>CONTROLS AND CONTEXT</h1>", unsafe_allow_html=True)
st.markdown(
    "<h3 style='text-align: center; color: #a78bfa; font-weight: 400;'>What the model controls for, and what is only context</h3>",
    unsafe_allow_html=True,
)
st.markdown("---")

st.markdown("""
### What is in the model and what is not

The country-level model controls for **GDP, temperature and precipitation**. Wind speed, boundary-layer
height and COVID-19 stringency are added as robustness checks. Land cover and elevation are **not** in
the model. They do not change over time, so the country fixed effects already absorb them. I show them
here only as environmental context.
""")

tab1, tab2, tab3, tab4 = st.tabs(["GDP", "Land Cover", "Elevation", "Climate"])

with tab1:
    st.markdown("""
    ### Gross Domestic Product (2019–2024 average)

    GDP is a **control variable** in the difference-in-differences model, for the size of each economy.
    A few large economies are much bigger than all the others, so this map uses a **log₁₀ colour scale**
    to make the differences across all 36 countries visible.
    """)
    render_map("gdp_choropleth_map.png", "gdp_choropleth_map.html")
    st.markdown(
        "<p class='caption-text'>Source: Eurostat (EU-27), World Bank Open Data (comparison group)</p>",
        unsafe_allow_html=True,
    )

with tab2:
    st.markdown("""
    ### Dominant land cover class (EU-27)

    Each country is shaded by its largest ESA WorldCover land cover class, as background context. Land
    cover **does not change over time** here, so in the causal model the country fixed effects absorb it
    and it is not entered as a separate regressor.
    """)
    render_map("land_cover_dominant_class_map.png", "land_cover_dominant_class_map.html")
    st.markdown(
        "<p class='caption-text'>Source: ESA WorldCover 10m v200 (2021), EU-27 only</p>",
        unsafe_allow_html=True,
    )

with tab3:
    st.markdown("""
    ### Mean elevation (EU-27)

    Elevation shows the shape of the land. Terrain can affect how pollution spreads and where people
    live. Like land cover, elevation **does not change over time**, so the country fixed effects absorb
    it and it is not entered as a separate regressor.
    """)
    render_map("dem_elevation_map.png", "dem_elevation_map.html")
    st.markdown(
        "<p class='caption-text'>Source: Copernicus DEM GLO-30, EU-27 only</p>",
        unsafe_allow_html=True,
    )

with tab4:
    st.markdown("""
    ### Mean temperature (2019–2024 average)

    Temperature and precipitation are **time-varying controls** in the causal model. They take out the
    changes in NO₂ that come from the weather and not from policy. For example, colder months tend to
    show more pollution because of heating.
    """)
    render_map("climate_temperature_map.png", "climate_temperature_map.html")
    st.markdown(
        "<p class='caption-text'>Source: ERA5 Reanalysis, Copernicus Climate Data Store</p>",
        unsafe_allow_html=True,
    )

st.markdown("---")
st.markdown(
    "<p class='caption-text' style='text-align:center;'>GPIE — Green Policy Intelligence Engine</p>",
    unsafe_allow_html=True,
)