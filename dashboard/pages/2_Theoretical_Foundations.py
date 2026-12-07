import streamlit as st
import os

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import sys
sys.path.append(PROJECT_ROOT)
from styles import apply_custom_style, PALETTE

st.set_page_config(page_title="Atmospheric Physics — GPIE", layout="wide")
apply_custom_style()

st.markdown("<h1 style='text-align: center;'>HOW THE SATELLITE SEES NO₂</h1>", unsafe_allow_html=True)
st.markdown(
    f"<h3 style='text-align: center; color: {PALETTE['coral']}; font-weight: 400;'>"
    "How TROPOMI measures NO₂ from about 800 km up</h3>",
    unsafe_allow_html=True,
)
st.markdown("---")

# Diagram
IMG_PATH = os.path.join(PROJECT_ROOT, "outputs", "plots", "tropomi_example_day.png")
col_a, col_b, col_c = st.columns([0.2, 5.9, 0.2])
with col_b:
    if os.path.exists(IMG_PATH):
        st.image(IMG_PATH, width="stretch")
    else:
        st.warning("Figure not found at outputs/plots/tropomi_example_day.png")
    st.markdown(
        f"<p style='text-align:center; color:{PALETTE['text_muted']}; font-size:0.85rem; margin-top:6px;'>"
        "One day of my own data: the Sentinel-5P TROPOMI tropospheric NO₂ raster for 8 September 2023 "
        "(plot_tropomi_example_day.py). Every monthly mean in GPIE pools a month of daily rasters like this one.</p>",
        unsafe_allow_html=True,
    )

st.markdown("---")

# Section 1: why NO2, why from space
st.markdown("### Why NO₂ can be seen from space at all")

st.markdown("""
Everything in GPIE rests on a gas measured by a satellite, not by a sensor on the ground. So I have to
trust one piece of physics: **NO₂ absorbs sunlight at very specific wavelengths, and that absorption can
be measured from far away.**

Sunlight passes down through the atmosphere, and NO₂ molecules in its path absorb part of it in the
visible range (TROPOMI's NO₂ fit window is about 405–465 nm). They leave a pattern of many narrow
**absorption bands**, and that pattern is what tells NO₂ apart from other gases. The rest of the light
bounces off the ground and the air back up to space, where TROPOMI's spectrometer on Sentinel-5P records
it. How much light is absorbed follows the **Beer–Lambert law**:
""")

st.latex(r"I = I_0 \, e^{-\sigma N L}")

st.markdown("""
Here **I₀** is the incoming solar intensity, **σ** is how strongly NO₂ absorbs at a given wavelength (its
absorption cross-section), **N** is the NO₂ number density, and **L** is the length of the path the light
travelled. σ is known from laboratory measurements (it changes with wavelength and temperature), and I₀
and I are what the spectrometer records. So the equation can be turned around to solve for **N·L**. This
is what is actually retrieved, and it is called the **slant column density**.
""")

st.markdown("---")

# Section 2: from slant column to a policy-relevant number
st.markdown("### From a slant column to the number GPIE uses")

st.markdown("""
The slant column is NO₂ added up along the **slant path** the sunlight actually took. That path depends
on the angle of the sun and the angle the satellite looks from, and both change from pixel to pixel and
from orbit to orbit. To make values comparable across places and days, the slant column is divided by an
**air mass factor (AMF)**. This correction takes account of the viewing geometry, how much the surface
reflects, cloud cover and how NO₂ is spread with height. The result is the **vertical column density
(VCD)**, in mol/m², which no longer depends on the viewing geometry. GPIE uses the tropospheric column,
which is what is left after the stratospheric part is estimated and taken out. That is the number in the
figure above and the number in my models.

Two things here matter for whether GPIE can be trusted. First, this is a **calibrated physical
measurement**. It does not come from any national reporting system or from an inventory sent in by a
government, so it can test whether the European Climate Law changed real pollution, and not just what
governments chose to report. Independent does not mean unbiased, though. The retrieval depends on cloud
screening, surface reflectivity, viewing geometry and the assumed height profile of NO₂, and these errors
change with season and region. Second, TROPOMI's native pixel (3.5 × 7 km until August 2019, 3.5 × 5.5 km
since) is small enough to pick out single urban and industrial hotspots. You can see them in the figure
above over the Low Countries, the Ruhr, London and the Po Valley. That is what makes both the
country-level and the 0.1° pixel-level analysis possible.
""")

st.markdown("---")

st.markdown(
    f"<p class='caption-text' style='text-align:center;'>GPIE: how the satellite measures NO₂</p>",
    unsafe_allow_html=True,
)
