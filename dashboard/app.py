import streamlit as st
import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from styles import apply_custom_style, PALETTE

# I build paths from this file so they work both locally and on Streamlit Cloud.
BASE_DIR = os.path.dirname(os.path.abspath(__file__))   # .../dashboard
ROOT_DIR = os.path.dirname(BASE_DIR)                      # repo root

st.set_page_config(
    page_title="GPIE — Green Policy Intelligence Engine",
    layout="wide",
    initial_sidebar_state="expanded",
)

apply_custom_style()

st.markdown(
    "<h1 style='text-align: center;'>GREEN POLICY INTELLIGENCE ENGINE</h1>",
    unsafe_allow_html=True,
)
st.markdown(
    f"<h3 style='text-align: center; color: {PALETTE['coral']}; font-weight: 400;'>Membership or Instruments? Satellite NO₂, Baseline Pollution and the European Climate Law</h3>",
    unsafe_allow_html=True,
)

st.markdown(
    f"""
    <style>
        .doi-badge-link {{ text-decoration:none; }}
        .doi-badge-card {{ transition: transform 0.18s ease, box-shadow 0.18s ease, filter 0.18s ease; cursor: pointer; }}
        .doi-badge-link:hover .doi-badge-card {{ transform: translateY(-3px) scale(1.02); box-shadow: 0 10px 32px rgba(248, 131, 121, 0.6); filter: brightness(1.08); }}
    </style>
    <div style="display:flex; justify-content:center; flex-wrap:wrap; gap:16px; margin: 10px 0 18px 0;">
        <a href="https://eartharxiv.org/repository/view/14824/" target="_blank" class="doi-badge-link" style="text-decoration:none;">
            <div class="doi-badge-card" style="
                display:flex; align-items:center; gap:18px;
                background: linear-gradient(145deg, #052226, {PALETTE['slate']});
                border: 2px solid {PALETTE['coral']};
                border-radius: 14px;
                padding: 16px 32px;
                box-shadow: 0 4px 20px rgba(248, 131, 121, 0.35);
            ">
                <div style="text-align:left;">
                    <div style="color:{PALETTE['chantilly']}; font-family:'Inter',sans-serif; font-weight:800; font-size:1.05rem; letter-spacing:0.4px; display:flex; align-items:center; gap:8px;">
                        <span>PREPRINT ON EARTHARXIV</span>
                        <span style="opacity:0.8; font-size:0.95rem;">↗</span>
                    </div>
                    <div style="color:{PALETTE['text']}; font-family:'Inter',sans-serif; font-weight:900; font-size:1.35rem; margin-top:2px;">
                        Read the preprint
                    </div>
                </div>
            </div>
        </a>
        <a href="https://doi.org/10.5281/zenodo.21756660" target="_blank" class="doi-badge-link" style="text-decoration:none;">
            <div class="doi-badge-card" style="
                display:flex; align-items:center; gap:18px;
                background: linear-gradient(145deg, #052226, {PALETTE['slate']});
                border: 2px solid {PALETTE['coral']};
                border-radius: 14px;
                padding: 16px 32px;
                box-shadow: 0 4px 20px rgba(248, 131, 121, 0.35);
            ">
                <div style="text-align:left;">
                    <div style="color:{PALETTE['chantilly']}; font-family:'Inter',sans-serif; font-weight:800; font-size:1.05rem; letter-spacing:0.4px; display:flex; align-items:center; gap:8px;">
                        <span>CODE AND DATA ON ZENODO</span>
                        <span style="opacity:0.8; font-size:0.95rem;">↗</span>
                    </div>
                    <div style="color:{PALETTE['text']}; font-family:'Inter',sans-serif; font-weight:900; font-size:1.35rem; margin-top:2px;">
                        Get the archive
                    </div>
                </div>
            </div>
        </a>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown("---")

col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric("COUNTRIES", "36", "EU-27 + 9-Country Control")
with col2:
    st.metric("STUDY PERIOD", "2019–2024", "6 years")
with col3:
    st.metric("DAILY RASTERS", "2,192", "Sentinel-5P TROPOMI NO₂, 0.1°")
with col4:
    st.metric("METHOD", "DiD", "Country and pixel level")

st.markdown("---")

st.markdown(
    f"""
    <div style="padding: 20px 26px; margin: 4px 0 20px 0; background: rgba(248, 131, 121, 0.06);
                border: 1px solid rgba(0, 135, 149, 0.3); border-left: 4px solid {PALETTE['coral']};
                border-radius: 10px;">
        <p style="color:{PALETTE['coral']}; text-transform:uppercase; letter-spacing:1.5px;
                  font-weight:700; font-size:0.85rem; margin-bottom:8px;">In short</p>
        <p style="color:{PALETTE['text']}; font-size:1rem; line-height:1.6; margin:0;">
            Satellites make it easy to compare pollution in countries that adopted a policy with countries
            that did not. I wanted to know what that comparison really picks up when the two groups start at
            different pollution levels. I used the European Climate Law as the test case: it has a clear date
            and a clear border, but no plausible reason to cut NO₂ on that date. A country-level
            difference-in-differences says NO₂ fell about 4% more in the EU-27 than in nine neighbouring
            non-EU countries. The estimate is fragile, though, and it only shows up two years after the law.
            Most of it comes from the EU-27 being more polluted to begin with. When I compare EU and non-EU
            pixels that started at the same level, the estimate is close to zero. So the data do not need an
            effect at the EU border, but they cannot rule one out either. NO₂ fell most in the polluted
            north-west, inside and outside the EU, and the data cannot say why.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown("""
### What GPIE is

**GPIE** turns 2,192 daily Sentinel-5P TROPOMI NO₂ rasters into monthly panels, one for countries and
one for pixels, and uses them to test a common way of evaluating policy. I compare a country-level
difference-in-differences with a pixel-level comparison of places that started at the same pollution
level, and I map where NO₂ fell across Europe. The research paper is the reference for every result.

**Research question:** when treated and comparison countries start at different pollution levels, what
does a country-level DiD on satellite NO₂ actually identify?

### Pages

Use the sidebar:
- **Study Design**: which countries are compared with which
- **Theoretical Foundations**: how the satellite measures NO₂, and why that measurement does not depend on what governments report
- **Environmental Data**: NO₂ across Europe, with vegetation health as context
- **Before After**: NO₂ and NDVI by country, 2019 against 2024
- **Control Variables**: the GDP and climate controls in the model, with land cover and elevation as context
- **Methodology**: how the analysis changed, what I corrected and what it cannot show
- **Causal Results**: the paper's results, from the country estimate to its timing, starting pollution and geography
- **India Transferability**: the download step run on a country outside Europe (supplementary)
- **Interactive Maps**: the main maps and charts, with hover and zoom
- **Explore Trends**: NO₂ and NDVI over time, country by country
- **About Data**: the full dataset and where each source comes from
- **Pixel Level Check**: did NO₂ fall where the EU is, or where pollution was high?
""")

st.markdown("---")

# Full project documentation
st.markdown(
    f"""
    <p style="text-align:center; color:{PALETTE['coral']}; text-transform:uppercase;
              letter-spacing:1.5px; font-weight:700; font-size:0.95rem; margin-bottom:14px;">
        Documents
    </p>
    """,
    unsafe_allow_html=True,
)

# I offer the PDFs in static/ if they are there, otherwise the Markdown files from docs/.
_all_docs = [
    {"label": "Executive Summary", "stem": "GPIE_Executive_Summary"},
    {"label": "Research Paper", "stem": "GPIE_Research_Paper"},
    {"label": "Development Log", "stem": "GPIE_Development_Log"},
]
_available = []
for _d in _all_docs:
    _pdf = os.path.join(BASE_DIR, "static", _d["stem"] + ".pdf")
    _md = os.path.join(ROOT_DIR, "docs", _d["stem"] + ".md")
    if os.path.exists(_pdf):
        _available.append((_d["label"], _pdf, "application/pdf"))
    elif os.path.exists(_md):
        _available.append((_d["label"], _md, "text/markdown"))

if _available:
    _cols = st.columns(len(_available))
    for _col, (_label, _path, _mime) in zip(_cols, _available):
        with _col:
            with open(_path, "rb") as _f:
                st.download_button(
                    label=f"Download {_label}",
                    data=_f.read(),
                    file_name=os.path.basename(_path),
                    mime=_mime,
                    width="stretch",
                )

st.markdown(
    f"""
    <div style="text-align: center; padding: 16px; margin: 18px 0; background: rgba(0, 135, 149, 0.06); border: 1px solid rgba(248, 131, 121, 0.25); border-radius: 10px;">
        <strong style="color: {PALETTE['text']};">GitHub Repository:</strong>
        <a href="https://github.com/sakshimaske303-commits/GPIE" target="_blank" style="color: {PALETTE['coral']};">github.com/sakshimaske303-commits/GPIE</a>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown("---")

st.markdown(
    f"""
    <div style="text-align: center; padding: 25px; background: rgba(0, 135, 149, 0.06); border: 1px solid rgba(248, 131, 121, 0.25); border-radius: 12px;">
        <p style="color: {PALETTE['text_muted']}; text-transform: uppercase; letter-spacing: 2px; font-size: 0.8rem;">Developed by</p>
        <h2 style="color: {PALETTE['lagoon']}; margin: 5px 0;">SAKSHI D. MASKE</h2>
        <p style="color: {PALETTE['coral']}; font-weight: 600;">Satellite data and environmental policy</p>
    </div>
    """,
    unsafe_allow_html=True,
)