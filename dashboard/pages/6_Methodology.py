import streamlit as st
import sys
import os

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.append(PROJECT_ROOT)
from styles import apply_custom_style, PALETTE

apply_custom_style()

st.markdown("<h1 style='text-align: center;'>METHODOLOGY AND LIMITATIONS</h1>", unsafe_allow_html=True)
st.markdown(
    "<h3 style='text-align: center; color: #a78bfa; font-weight: 400;'>How the analysis changed, step by step</h3>",
    unsafe_allow_html=True,
)
st.markdown("---")

st.markdown("""
### Data sources

GPIE uses eight data sources for 2019–2024, for 36 countries: the EU-27 and nine non-EU comparison
countries (UK, Norway, Switzerland, Iceland, Albania, Bosnia and Herzegovina, Montenegro, North Macedonia,
Serbia). The main model uses NO₂, ERA5 temperature and precipitation, and GDP. NDVI is a secondary
outcome. Land cover, elevation and EUR-Lex records are only descriptive context. EEA ground stations, the
Oxford COVID-19 stringency index and World Bank real GDP per capita are used only as checks. I also
downloaded WorldPop population, but only for 2019–2020, and it is not used:
""")

col1, col2 = st.columns(2)
with col1:
    st.markdown("""
    - **NO₂**: Sentinel-5P TROPOMI (Sentinel Hub Process API, daily rasters)
    - **NDVI**: CGLS 300m (Sentinel Hub Statistical API)
    - **Climate**: ERA5 Reanalysis (temperature, precipitation)
    - **GDP**: Eurostat (EU-27) + World Bank (comparison group)
    """)
with col2:
    st.markdown("""
    - **Land Cover**: ESA WorldCover 10m v200
    - **Elevation**: Copernicus DEM GLO-30
    - **Policy Records**: EUR-Lex (EU Green Deal legislation)
    - **Administrative Boundaries**: Eurostat GISCO (NUTS) + GADM
    """)

st.markdown("---")

st.markdown("### How the analysis changed")

with st.expander("**Step 1: The first model, EU countries only**", expanded=False):
    st.markdown("""
    My first causal model compared all 27 EU countries before and after the European Climate Law
    (adopted 30 June 2021, in force 29 July 2021; July 2021 is the first post month), with country and
    seasonal fixed effects. It found a statistically significant fall in NO₂ (p = 0.026, with the
    classical, non-clustered standard errors I used at the time).

    **A correction I made later**: I had not re-estimated this first figure with the cluster-robust
    standard errors I use everywhere else in the project (Step 5). Re-estimated cluster-robust, the same
    NO₂ coefficient gives p = 0.041 with normal critical values, or about 0.05 with the t-distribution
    (clusters minus one degrees of freedom) that the current scripts use. So it is borderline at 5%. This
    does not change the conclusion below. It matters more for the first NDVI model (see the *Causal
    Results* page): its original p = 0.128 (not significant) becomes p = 0.0017 (significant) after the
    same correction.

    **The problem**: all 27 countries were treated at the same time, so there was no untreated group to
    compare with. That makes it impossible to tell a real policy effect apart from a general, ongoing fall
    in pollution, whatever standard errors are used.

    **Reproducing this figure**: I later added an explicit `time_trend` control to `causal_inference.py`
    as a diagnostic (see Step 2), so that script no longer gives p = 0.026 / p = 0.041 on its own. The
    original specification, with the same data and fixed effects but without `time_trend`, is in
    `causal_inference_initial_model.py`.
    """)

with st.expander("**Step 2: Placebo test**", expanded=False):
    st.markdown("""
    To check the result, I ran the same model again with the treatment date moved to 30 June 2020, a date
    with no relevant policy event.

    **The result**: the placebo found an equally significant "effect" (p = 0.004, cluster-robust), even
    more significant than the real one. So the single-cohort design could not separate a break at the
    policy date from Europe's ongoing fall in NO₂. Adding a linear time trend points the same way: with the
    trend in the model, the original estimate is no longer significant (p = 0.186, cluster-robust). (The
    placebo was run on the full 2019–2024 panel, not only on pre-treatment data.)
    """)

with st.expander("**Step 3: A comparison group outside the EU**", expanded=False):
    st.markdown("""
    I added nine non-EU European countries as a comparison group: **UK, Norway, Switzerland, Iceland,
    Albania, Bosnia and Herzegovina, Montenegro, North Macedonia, and Serbia**. I chose them because they
    are close to the EU-27 in geography and economy and are not directly bound by the Climate Law. They
    are not fully untouched by EU climate policy: Norway and Iceland are in the EU ETS through the EEA,
    Switzerland's ETS has been linked to the EU ETS since 2020, and the Western Balkans agreed to align
    with the Green Deal in the 2020 Sofia Green Agenda. This needed:
    - New boundary data (GADM Level 0 for UK/Norway/Switzerland; NUTS directly for the remaining six)
    - Satellite data for all 36 countries
    - A second GDP source (World Bank API) for the non-EU countries

    This gave the two-group difference-in-differences model on the *Causal Results* page.
    """)

with st.expander("**Step 4: Event study**", expanded=False):
    st.markdown("""
    To check the overall DiD result further, I estimated the treatment effect separately for 23 quarters
    (2019Q1–2024Q4, relative to 2021Q2) instead of as one average. Five of the nine pre-treatment quarters
    differ significantly from the reference quarter. The coefficients follow a seasonal pattern (positive
    in Q1/Q4, negative in Q2/Q3) both before and after treatment. That fits a bigger seasonal NO₂ cycle in
    the more polluted EU countries, not a response dated to the law. Step 6 confirms it: once the EU gets
    its own seasonal cycle, the pre-treatment differences are no longer significant. The 23 coefficients
    come from one regression, so they are not independent tests.
    """)

with st.expander("**Step 5: Clustered standard errors and more robustness checks**", expanded=False):
    st.markdown("""
    I re-estimated all models with standard errors clustered by country. This is the usual correction for
    panel data, where a country's monthly values are correlated over time (plain OLS standard errors
    understate the real uncertainty).

    I ran more robustness checks on the baseline model, which has a seasonal cycle common to both groups
    (−1.52 × 10⁻⁶, p = 0.018). The paper reports the same checks for the main model, on the *Results*
    page. Removing GDP barely moves the coefficient (−1.49 × 10⁻⁶, p = 0.061; a sensitivity check, not a
    formal bad-control test). The log-outcome model gives −4.2% (p = 0.041). Moving the treatment date by
    ±6/±12 months gives a significant estimate at **every** date (p between 0.006 and 0.035), including two
    dates before the law existed. By the logic of Step 2, the design does not tie the EU-specific fall to
    the date of the Climate Law. Adding an EU-specific linear trend removes the treatment-date effect
    (+8.7 × 10⁻⁷, p = 0.251), while the trend itself is significant (−7.9 × 10⁻⁷ per year, p = 0.022). So
    it is a steady, faster fall, not a step. A split by baseline pollution, made after seeing the results,
    finds the fall in the 14 higher-baseline countries (p = 0.006; log −6.4%, p = 0.012) and none in the 13
    lower-baseline countries (p = 0.761). The minimum detectable *pooled* effect at 80% power is ~5.5% of
    the EU-27's pre-treatment NO₂.

    The **secondary NDVI outcome** shows a significant relative fall under the two-group design (see the
    *Causal Results* page). Its first single-cohort model, re-estimated with cluster-robust standard
    errors, was already significant (p = 0.0017, not the originally reported p = 0.128). Full details and
    every reported number are in the Research Paper in the project repository.
    """)

with st.expander("**Step 6: Checks on identification and inference**", expanded=False):
    st.markdown("""
    Then I tested the baseline model on four weak points.

    - **Specification.** Year-month fixed effects and an EU-specific seasonal cycle give −1.34 × 10⁻⁶
      (p = 0.022). With them, the pre-treatment blocks are no longer significant (joint p = 0.292). Adding
      ERA5 wind speed and boundary-layer height (which dilute NO₂) does not move the estimate.
    - **Timing.** In 12-month blocks, the first two years after the law show nothing (p = 0.98 and 0.45).
      The fall appears only from July 2023 (−2.18 × 10⁻⁶, p = 0.012).
    - **Few comparison countries.** A wild cluster bootstrap agrees with the clustered p-value (p = 0.018),
      but randomization inference on the coefficient does not (p = 0.17; p = 0.046 on the t-statistic).
      Dropping any one comparison country changes little.
    - **COVID-19 and the energy crisis.** The Oxford stringency index does not move the estimate, and
      leaving out either period keeps it in place.

    I also checked 24 sample days: the NO₂ values come from one reprocessed TROPOMI record (v2.4.0) up to
    July 2022, so there is no processor change at the treatment date.
    """)

with st.expander("**Step 7: Pixel-level check**", expanded=False):
    st.markdown("""
    I kept every daily 0.1° raster and grouped the pixels by their NO₂ level before treatment. The fall
    grows with that level. Comparing EU and comparison pixels within the same class cuts the estimate from
    −1.34 × 10⁻⁶ to −0.21 × 10⁻⁶ (p = 0.348). Country by country, polluted areas fell 15–25% in
    north-western Europe, including the United Kingdom and Switzerland, and 0–6% in south-eastern Europe,
    including EU members. Within each region the difference across the EU border is small and not
    significant, but with few comparison countries the intervals are wide. Details are on the *Pixel Level
    Check* page.
    """)

with st.expander("**Step 8: Stress tests**", expanded=False):
    st.markdown("""
    Then I went through the whole project again and tested choices I had not stated. The country-level
    estimate weakens without November–February (−0.81 × 10⁻⁶, p = 0.11), with countries weighted by area
    (−0.96 × 10⁻⁶, p = 0.11) and with log GDP (−0.94 × 10⁻⁶, p = 0.21). Later, with real GDP per capita
    from the World Bank in place of nominal GDP, it is −1.36 × 10⁻⁶ (p = 0.072), and the matched pixel
    estimate stays at −0.21. Four country means in December 2023 are negative, which is physically
    impossible, and dropping that one month shrinks the late fall. The "matched" pixel result turned out to
    be an average of two opposite comparisons (against UK/Norway/Switzerland/Iceland: +0.20; against the
    Western Balkans: −0.38). When countries are put into the two groups at random, the DiD estimate follows
    the pre-treatment gap between the groups (r = −0.81) and is significant in 8.3% of draws. Matched
    against western Turkey, which is outside the sample, the EU difference stays (−1.43 × 10⁻⁶), so the
    matched result depends on where the comparison pixels are. All p-values now use a t distribution with
    clusters − 1 degrees of freedom.
    """)

with st.expander("**Step 9: Composition checks**", expanded=False):
    st.markdown("""
    These checks test the composition explanation, that the EU-27 simply started out more polluted,
    directly (`causal_inference_additional_checks.py`). At country level the estimate is −0.73 × 10⁻⁶
    (p = 0.054) without the Netherlands and Belgium, and −0.11 × 10⁻⁶ (p = 0.71) when I keep only countries
    no more polluted than the United Kingdom. On the log scale, more polluted countries lost a bigger share
    of their NO₂ (log pre-level × post −0.080, p = 0.005), and the EU term is +0.005 (p = 0.72). At pixel
    level the matched estimate shows no break at the law in 12-month blocks (all p ≥ 0.22) and does not
    change without March 2020 – June 2021 (−0.23 × 10⁻⁶).
    """)

with st.expander("**Step 10: Positive control**", expanded=False):
    st.markdown("""
    To check that the models can find a real effect when there is one, I add a known proportional reduction (2.5%, 5% or 10%)
    to EU-27 NO₂ from July 2021 and run them again (`causal_inference_positive_control.py`). The country model
    recovers the added reduction in full and the matched pixel model about four-fifths. A 2.5% reduction moves
    the matched estimate from −0.21 to −0.80 × 10⁻⁶ (p = 0.002); with 80% power it detects a uniform reduction
    of 2.7% (0.65 × 10⁻⁶). With 999 random groups of 27 countries, the country model
    detects a 5% reduction in 40% of them and a 10% reduction in 69%.
    """)

with st.expander("**Step 11: Ground stations**", expanded=False):
    st.markdown("""
    I checked the satellite data against 1,543 EEA background stations (`validate_eea_stations.py`). Monthly station
    and pixel values agree (r = 0.68). The main model on station data gives an EU-27 decline of −4.0% of the
    pre-treatment mean (p = 0.12), close to the −4.5% from the satellite at the same stations, and the station estimate
    does not depend on winter. In December 2023 stations in Denmark and Sweden fell by only 16% and 7%, while the satellite
    values there turned negative, so most of that month's drop is a retrieval artefact. The United Kingdom has EEA data only for 2019, so it is not in this check.
    """)

st.markdown("---")

st.markdown("### Two more checks: synthetic control and spatial diagnostics")

st.markdown("""
The comparison group invites two objections: that weighting all nine countries equally may not match
what the EU-27 would have done without the law, and that country values may not be spatially
independent. I tested both.

**Synthetic control** (Abadie, Diamond &amp; Hainmueller, 2010) fits convex donor weights to match the
EU-27's pre-treatment NO₂ series, plus a constant (intercept) adjustment. (An earlier version called this
a ridge-augmented synthetic control. The ridge term reduced to that constant shift, so I now label it as
what it does.) All nine comparison countries are donors (weights: Serbia 45%, Switzerland 43%, UK 11%).
Using the 27 pre / 36 post months where every series is observed, the post-treatment gap is −1.45×10⁻⁶ and
the pre-treatment fit error (RMSPE) is 2.29×10⁻⁶. The EU-27 gap ranks 2nd of 10 in the in-space placebo,
behind the United Kingdom. With ten units, that is weak evidence either way.

**Moran's I** (KNN-4 weights on country centroids, because Cyprus, Malta and Iceland have no land
neighbours in the sample) checks for dependence across borders, which country-clustered standard errors
do not handle. Raw NO₂ levels are strongly clustered (Global Moran's I = 0.578, p = 0.001). The DiD
residuals, tested month by month, are also clustered (median I = 0.347; significant in 59 of 72 months).
So the fixed effects do not remove the spatial dependence, and the clustered p-values are likely too
small. (An earlier version reported I = 0.069, p = 0.135 on country-averaged residuals. With country fixed
effects those averages are exactly zero, so that test told me nothing.) Local Moran's I (LISA) finds a
High-High cluster (Benelux, Germany, Switzerland, UK) and a Low-Low cluster (Estonia, Finland, Sweden,
Norway, Iceland), with Denmark and Ireland as significant Low-High outliers.

Neither check supports reading the pooled estimate as an effect of the Climate Law. The synthetic control
gap is about the size of the DiD estimate and ranks high among the placebos, but with ten units and the
same composition problem it cannot separate the EU from its starting level. The spatial result means the
reported p-values are, if anything, too small. Neither check is part of the paper.
""")

st.markdown("---")

st.markdown("### Limitations")

st.warning("""
**Data correction**: earlier versions of this project built "monthly" NO₂ from Sentinel Hub's
Statistical API with monthly intervals. Sentinel Hub clips Sentinel-5P requests to the last 24 hours of
each interval, so those values were really end-of-month snapshots. That is why their coverage was patchy.
The NO₂ series is now built from one raster per day (Process API, 0.1° grid, QA ≥ 0.75) pooled into true
monthly means, and NDVI from monthly means of the dekadal composites. I re-estimated every number on this
dashboard, and the earlier pooled null (p = 0.101) no longer stands.

**What the result shows and what it does not**: NO₂ fell about 4% more in the EU-27 than in the
comparison group (main model −1.34 × 10⁻⁶, p = 0.022). This is not evidence that the Climate Law worked.
Nothing changes in the first two years after the law, every shifted date is significant, an EU-specific
trend absorbs the effect, and most of the estimate comes from the EU-27 starting out more polluted. Even
with the corrected daily data, eight country-months, all in December or January at high latitudes, have
negative means, and winter months carry much of the estimate. With nine comparison clusters and spatially
correlated residuals, the p-values are also likely too small.

**Limit of the pixel-level check**: its highly polluted comparison pixels are mostly in the United
Kingdom, which shares EU-derived vehicle emission standards. So it separates EU membership from pollution
level, but not EU-origin regulation from its absence.
""")

st.warning("""
**The NDVI finding is exploratory, not causal, and it is not part of the paper.** With the baseline model
and the same comparison-group design as NO₂, NDVI shows a statistically significant relative fall
(−0.0194, p = 0.008). But this analysis does not control for land-use change, vegetation stress from
drought or rainfall, or changes in agricultural policy between the two groups. Any of these could drive
the result without the Climate Law. I report it only as an exploratory association, not as evidence that
the Climate Law affected vegetation.
""")

st.info("""
**I left out Module 9 (Economic Efficiency Ranking) on purpose.** Ranking policies by "cost per unit of
environmental improvement" needs a measurable improvement to rank. Module 8 did not find an NO₂
improvement that can be credited to a specific policy, so building such a ranking would mean inventing
significance the data do not support.
""")

st.markdown("---")
st.markdown(
    "<p class='caption-text' style='text-align:center;'>GPIE — Green Policy Intelligence Engine | Developed by Sakshi D. Maske</p>",
    unsafe_allow_html=True,
)