import streamlit as st
import streamlit.components.v1 as components
import sys
import os

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.append(PROJECT_ROOT)
from styles import apply_custom_style, PALETTE


def render_map(png_name, html_name, height=560):
    # I always show the PNG from my map_*.py scripts. The old HTML maps use outdated data.
    st.image(os.path.join(PROJECT_ROOT, "outputs", "plots", png_name), width="stretch")

apply_custom_style()

st.markdown("<h1 style='text-align: center;'>BEFORE AND AFTER</h1>", unsafe_allow_html=True)
st.markdown(
    "<h3 style='text-align: center; color: #a78bfa; font-weight: 400;'>NO₂ and NDVI, 2019 against 2024</h3>",
    unsafe_allow_html=True,
)
st.markdown("---")

st.markdown("""
### 2019 against 2024

These maps show all 36 countries (the EU-27 and the nine comparison countries) in **2019**, the year
before treatment, and in **2024**, the latest full year of data. Both panels in each pair use the
**same colour scale**, so a change in colour is a real change and not a result of the scaling.
""")

tab1, tab2 = st.tabs(["NO₂ (Nitrogen Dioxide)", "NDVI (Vegetation Health)"])

with tab1:
    render_map("no2_before_after_map.png", "no2_before_after_map.html")

    st.markdown("---")

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
        #### What the map shows

        NO₂ is lower in 2024 than in 2019 across much of the EU-27, most clearly in the Benelux countries
        and Germany. The Western Balkan comparison countries change little. These are country-level
        annual means, so this only describes what happened.
        """)
    with col2:
        st.markdown("""
        #### What it cannot show

        A before-and-after map cannot show what the Climate Law did. The *Causal Results* page shows that
        the EU-27 fell more than the comparison group at country level, that the fall is not timed to the
        law, and that most of it disappears when I compare areas that started at the same pollution level.
        """)

with tab2:
    render_map("ndvi_before_after_map.png", "ndvi_before_after_map.html")

    st.markdown("---")

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
        #### What the map shows

        Vegetation across Europe looks fairly stable between 2019 and 2024. There is no big shift like
        the NO₂ fall in the other tab.
        """)
    with col2:
        st.markdown("""
        #### Why it is here

        NDVI is only context and is not part of the research paper. An earlier supplementary model
        (baseline specification, same comparison group as NO₂) found a small relative fall in EU-27
        NDVI (−0.0194, p = 0.008). This is an exploratory association only, because land-use change,
        drought and agricultural policy are not controlled for (see the *Methodology* page).
        """)

st.markdown("---")
st.markdown(
    "<p class='caption-text' style='text-align:center;'>GPIE — Green Policy Intelligence Engine</p>",
    unsafe_allow_html=True,
)