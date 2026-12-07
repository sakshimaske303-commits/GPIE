import streamlit as st
import sys
import os

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.append(PROJECT_ROOT)
from styles import apply_custom_style, PALETTE, embed_html

apply_custom_style()

st.markdown("<h1 style='text-align: center;'>STUDY DESIGN</h1>", unsafe_allow_html=True)
st.markdown(
    "<h3 style='text-align: center; color: #a78bfa; font-weight: 400;'>Who is compared with whom</h3>",
    unsafe_allow_html=True,
)
st.markdown("---")

st.markdown("""
### The problem

The European Green Deal and its Climate Law apply to **all 27 EU member states at the same time**, so
there is no EU country left without the law to compare against. Without a comparison group I cannot tell
a policy effect apart from a fall in pollution that would have happened anyway.

### What I did: a comparison group outside the EU

I added nine **non-EU European countries** as a comparison group. They are neighbours that are
**not bound** by the Climate Law: established Western European economies and EU accession candidates in
the Western Balkans. In one important way they are not comparable. Before the law the EU-27 was about
50% more polluted than this group, and the paper shows that most of the country-level estimate comes
from that gap. They are also not fully untouched by EU climate policy. Norway and Iceland are in the
EU ETS through the EEA, Switzerland's ETS has been linked to the EU ETS since 2020, and the Western
Balkans agreed to align with the Green Deal in the 2020 Sofia Green Agenda. Any overlap like this would
pull the estimate towards zero:
""")

col1, col2, col3 = st.columns(3)
with col1:
    st.info("**United Kingdom**\n\nAn EU member in 2019, and applied EU law through the 2020 transition period. Shares EU-derived vehicle emission standards.")
with col2:
    st.info("**Norway**\n\nNever an EU member. In the EEA and in the EU ETS.")
with col3:
    st.info("**Switzerland**\n\nNever an EU member. Its ETS has been linked to the EU ETS since 2020.")

col4, col5, col6 = st.columns(3)
with col4:
    st.info("**Iceland**\n\nNever an EU member. In the EEA and in the EU ETS.")
with col5:
    st.info("**Albania**\n\nEU accession candidate, not bound by the Climate Law. Signed the Green Agenda.")
with col6:
    st.info("**Bosnia and Herzegovina**\n\nEU accession candidate in the Western Balkans.")

col7, col8, col9 = st.columns(3)
with col7:
    st.info("**Montenegro**\n\nEU accession candidate in the Western Balkans.")
with col8:
    st.info("**North Macedonia**\n\nEU accession candidate in the Western Balkans.")
with col9:
    st.info("**Serbia**\n\nEU accession candidate, and the largest Western Balkans economy in the group.")

st.markdown("---")

st.markdown("### Where they are")
interactive_map_path = os.path.join(PROJECT_ROOT, "outputs", "interactive", "control_group_map.html")
if os.path.exists(interactive_map_path):
    with open(interactive_map_path, "r", encoding="utf-8") as f:
        embed_html(f.read(), height=560)
    st.markdown(
        "<p class='caption-text' style='text-align:center;'>Hover over a country to see its name and group. Layers can be switched on and off at the top right.</p>",
        unsafe_allow_html=True,
    )
else:
    st.image(os.path.join(PROJECT_ROOT, "outputs", "plots", "control_group_design_map.png"), width="stretch")

st.markdown("---")

st.markdown("""
### How the difference-in-differences works

I compare the *change* in each group, not the raw levels. Any trend shared by both groups across Europe,
such as cleaner technology or wider decarbonisation, then cancels out. What is left is the change that is
specific to the EU-27, as long as both groups would otherwise have moved in parallel.

**Treatment date**: the **European Climate Law** (Regulation (EU) 2021/1119) was adopted on
30 June 2021, published in the Official Journal on 9 July 2021 and entered into force on
29 July 2021. July 2021 is the first post-treatment month in every model.
""")

st.markdown("---")
st.markdown(
    "<p class='caption-text' style='text-align:center;'>GPIE — Green Policy Intelligence Engine</p>",
    unsafe_allow_html=True,
)