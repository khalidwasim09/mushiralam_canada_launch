"""
app.py — Mushir Alam Perfumes: Canada Expansion Dashboard
Streamlit interactive presentation of the full market analysis.

Run: streamlit run app/app.py
"""

import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as mtick
import matplotlib.patches as mpatches
import seaborn as sns
import warnings
warnings.filterwarnings("ignore")

from src.analysis import run_full_analysis

st.set_page_config(
    page_title="Mushir Alam — Canada Expansion",
    page_icon="🕌",
    layout="wide",
    initial_sidebar_state="expanded"
)

GOLD  = "#C5A028"
DARK  = "#1a1a2e"
ACCENT = "#e94560"
BLUE  = "#6699cc"

st.markdown("""
<style>
  .title-block { background: linear-gradient(135deg,#1a1a2e,#16213e);
    padding:2rem 2.5rem; border-radius:14px; margin-bottom:1.5rem; }
  .title-text  { color:#C5A028; font-size:2.2rem; font-weight:900; margin:0; }
  .sub-text    { color:#ccc; font-size:1rem; margin-top:0.3rem; }
  .kpi-card    { background:#1a1a2e; border-radius:10px; padding:1.2rem;
    text-align:center; border:1px solid #C5A02855; }
  .kpi-val     { font-size:2rem; font-weight:800; color:#C5A028; }
  .kpi-lbl     { font-size:0.8rem; color:#aaa; margin-top:0.2rem; }
  .rec-box     { background:#0d1b2a; border-left:4px solid #C5A028;
    padding:1rem 1.4rem; border-radius:0 8px 8px 0; margin:0.5rem 0; }
</style>
""", unsafe_allow_html=True)

@st.cache_data
def load():
    return run_full_analysis()

with st.spinner("Running analysis..."):
    results = load()

city_df  = results["city_scored"]
comp_df  = results["competitor_data"]
seg      = results["segmentation"]
trends   = results["market_trends"]
revenue  = results["revenue_projection"]
entry    = results["entry_matrix"]
survey   = results["survey_data"]

# ── HEADER ──────────────────────────────────────────────────────────────────
st.markdown("""
<div class="title-block">
  <p class="title-text">🕌 Mushir Alam Perfumes — Canada Market Entry Analysis</p>
  <p class="sub-text">Oud · Arabic Attars · Bakhoor · Spray Fragrances &nbsp;|&nbsp;
     Data-driven expansion strategy for the Canadian market</p>
</div>
""", unsafe_allow_html=True)

# ── KPIs ─────────────────────────────────────────────────────────────────────
k1, k2, k3, k4, k5 = st.columns(5)
kpis = [
    ("$198M", "Canadian Oud Niche 2024"),
    ("14%", "Annual Market Growth (CAGR)"),
    ("1.3M+", "Target Community (Top 3 Cities)"),
    ("$290K", "Year 1 Revenue Projection"),
    ("83%", "Diaspora Authenticity Gap"),
]
for col, (val, lbl) in zip([k1,k2,k3,k4,k5], kpis):
    col.markdown(f'<div class="kpi-card"><div class="kpi-val">{val}</div>'
                 f'<div class="kpi-lbl">{lbl}</div></div>', unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ── TABS ─────────────────────────────────────────────────────────────────────
tabs = st.tabs(["📈 Market Growth", "🏙️ City Targeting", "👥 Customer Segments",
                "💰 Competitor Pricing", "🚀 Revenue & Entry Strategy"])

# ── TAB 1: MARKET GROWTH ─────────────────────────────────────────────────────
with tabs[0]:
    st.markdown("### Canadian Fragrance Market — Is the Timing Right?")
    col1, col2 = st.columns(2)

    hist = trends[~trends["is_projected"]]
    proj = trends[trends["is_projected"]]

    with col1:
        fig, ax = plt.subplots(figsize=(7, 4))
        ax.plot(hist["year"], hist["oud_arabic_niche_cad_m"], "o-",
                color=GOLD, lw=2.5, markersize=6, label="Actual")
        ax.plot(proj["year"], proj["oud_arabic_niche_cad_m"], "o--",
                color=GOLD, lw=2, alpha=0.6, label="Projected")
        ax.fill_between(proj["year"], proj["oud_arabic_niche_cad_m"], alpha=0.12, color=GOLD)
        ax.set_title("Oud/Arabic Fragrance Niche — Canada (CAD Millions)\n~14% CAGR", fontweight="bold")
        ax.set_ylabel("CAD Millions")
        ax.yaxis.set_major_formatter(mtick.FormatStrFormatter("$%.0fM"))
        ax.legend(); ax.grid(True, alpha=0.3)
        st.pyplot(fig, use_container_width=True); plt.close()

    with col2:
        fig, ax = plt.subplots(figsize=(7, 4))
        ax.plot(hist["year"], hist["oud_market_share_pct"], "o-",
                color=ACCENT, lw=2.5, markersize=6)
        ax.fill_between(hist["year"], hist["oud_market_share_pct"], alpha=0.15, color=ACCENT)
        ax.plot(proj["year"], proj["oud_market_share_pct"], "o--",
                color=ACCENT, lw=2, alpha=0.6)
        ax.set_title("Oud Niche Share of Total Fragrance Market (%)", fontweight="bold")
        ax.set_ylabel("Market Share (%)")
        ax.yaxis.set_major_formatter(mtick.FuncFormatter(lambda x,_: f"{x:.1f}%"))
        ax.grid(True, alpha=0.3)
        st.pyplot(fig, use_container_width=True); plt.close()

    st.info("💡 **Key insight:** The oud/Arabic fragrance segment is growing 2.4× faster than the broader Canadian fragrance market. The window of opportunity — before major brands dominate — is now.")

# ── TAB 2: CITY TARGETING ─────────────────────────────────────────────────────
with tabs[1]:
    st.markdown("### Which Canadian Cities Should Mushir Alam Target First?")
    tier_colors = {
        "Priority — Launch Here": ACCENT,
        "Tier 1 — Target": GOLD,
        "Tier 2 — Consider": BLUE,
        "Tier 3 — Watch": "#cccccc",
    }

    col1, col2 = st.columns([1.2, 1])
    with col1:
        top10 = city_df.head(10)
        colors = [tier_colors.get(str(t), "#ccc") for t in top10["Priority_Tier"]]
        fig, ax = plt.subplots(figsize=(7, 5))
        bars = ax.barh(top10["City"][::-1], top10["Opportunity_Score"][::-1],
                       color=list(reversed(colors)), edgecolor="white")
        for bar, score in zip(bars, top10["Opportunity_Score"][::-1]):
            ax.text(bar.get_width()+0.8, bar.get_y()+bar.get_height()/2,
                    f"{score:.0f}", va="center", fontweight="bold", fontsize=9)
        patches = [mpatches.Patch(color=v, label=k) for k,v in tier_colors.items()]
        ax.legend(handles=patches, fontsize=7.5, loc="lower right")
        ax.set_xlabel("Opportunity Score (0–100)")
        ax.set_title("City Opportunity Scores", fontweight="bold")
        ax.set_xlim(0, 115)
        st.pyplot(fig, use_container_width=True); plt.close()

    with col2:
        st.markdown("#### Scoring Methodology")
        for factor, weight in {
            "Muslim Population (core buyers)": "28%",
            "Search Interest / Demand Signal": "20%",
            "Median Household Income": "15%",
            "South Asian Diaspora Size": "12%",
            "E-commerce Penetration": "10%",
            "Competition Density (negative)": "−15%",
        }.items():
            st.markdown(f'<div class="rec-box"><b>{weight}</b> &nbsp;{factor}</div>',
                        unsafe_allow_html=True)
        st.markdown("---")
        st.markdown("**Top 3 Recommended Launch Markets:**")
        for i, row in city_df.head(3).iterrows():
            st.markdown(f"**{i+1}. {row['City']}** — Score: {row['Opportunity_Score']:.0f}/100  \n"
                        f"Muslim pop: {row['Muslim_Population']:,} | "
                        f"Income: ${row['Median_HH_Income']:,}")

# ── TAB 3: CUSTOMER SEGMENTS ─────────────────────────────────────────────────
with tabs[2]:
    st.markdown("### Who Are the Canadian Buyers?")
    seg_df = seg["df"]
    seg_colors_map = {"Diaspora Loyalist": GOLD, "Premium Explorer": ACCENT, "Casual Gifter": BLUE}

    col1, col2, col3 = st.columns(3)
    seg_stats = seg_df.groupby("cluster_name").agg(
        Count=("age","count"),
        Avg_Monthly_Spend=("monthly_fragrance_spend_cad","mean"),
        Avg_WTP=("willingness_to_pay_cad","mean"),
        Avg_Income=("annual_income_cad","mean"),
        Loyalty=("brand_loyalty_score","mean"),
    ).round(0)

    personas = {
        "Diaspora Loyalist": ("🕌", "Grew up with oud. Buys for home, gifting, religious occasions. Extremely loyal to authentic Arabic brands. Highest bakhoor usage.", "Attars, Bakhoor, Oud Wood"),
        "Premium Explorer":  ("✨", "Non-diaspora or 2nd-gen buyer. Attracted to oud's luxury Western crossover appeal. Shops online heavily. Willing to pay premium.", "Spray EDPs, Oud blends"),
        "Casual Gifter":     ("🎁", "Buys fragrance occasionally as gifts for Eid, weddings, or family. Price-sensitive but receptive to value bundles.", "Gift sets, Attars"),
    }

    for col, seg_name in zip([col1,col2,col3], ["Diaspora Loyalist","Premium Explorer","Casual Gifter"]):
        icon, desc, prods = personas[seg_name]
        stats = seg_stats.loc[seg_name] if seg_name in seg_stats.index else {}
        with col:
            st.markdown(f"### {icon} {seg_name}")
            st.markdown(f"*{desc}*")
            st.markdown("---")
            if len(stats):
                st.metric("Monthly Spend", f"${stats['Avg_Monthly_Spend']:.0f}")
                st.metric("Will Pay Up To", f"${stats['Avg_WTP']:.0f}")
                st.metric("Loyalty Score", f"{stats['Loyalty']:.1f}/10")
            st.markdown(f"**Best products:** {prods}")

    st.markdown("---")
    # Channel preference
    fig, ax = plt.subplots(figsize=(10, 3.5))
    ch_data = seg_df.groupby(["cluster_name","purchase_channel"]).size().unstack(fill_value=0)
    ch_data_pct = ch_data.div(ch_data.sum(axis=1), axis=0) * 100
    ch_data_pct.T.plot(kind="bar", ax=ax,
                       color=[seg_colors_map.get(c, "#ccc") for c in ch_data_pct.index],
                       edgecolor="white")
    ax.set_title("Purchase Channel Preference by Segment", fontweight="bold")
    ax.set_xlabel(""); ax.set_ylabel("% of Segment")
    ax.yaxis.set_major_formatter(mtick.FuncFormatter(lambda x,_: f"{x:.0f}%"))
    ax.legend(title="Segment", fontsize=9)
    ax.tick_params(axis="x", rotation=20)
    st.pyplot(fig, use_container_width=True); plt.close()

# ── TAB 4: COMPETITOR PRICING ─────────────────────────────────────────────────
with tabs[3]:
    st.markdown("### Where Does Mushir Alam Fit in the Market?")
    cat_colors = {"Mass Market":"#aaaaaa","Mid Market":BLUE,"Luxury":DARK,
                  "Local Specialist":GOLD,"Mushir Alam":ACCENT}

    col1, col2 = st.columns(2)
    posmap = comp_df[comp_df["Estimated_CA_Monthly_Units"].notna()].copy()
    with col1:
        fig, ax = plt.subplots(figsize=(7, 5))
        for cat, grp in posmap[~posmap["Is_Mushir_Alam"]].groupby("Category"):
            ax.scatter(grp["Price_CAD"], grp["Estimated_CA_Monthly_Units"],
                       label=cat, color=cat_colors.get(cat,"gray"),
                       s=110, alpha=0.85, edgecolors="white", linewidths=1.2)
            for _, r in grp.iterrows():
                ax.annotate(r["Brand"].split("(")[0].strip()[:18],
                            (r["Price_CAD"], r["Estimated_CA_Monthly_Units"]),
                            fontsize=6, xytext=(3,3), textcoords="offset points")

        ma = comp_df[comp_df["Is_Mushir_Alam"]]
        for _, r in ma.iterrows():
            ax.scatter(r["Price_CAD"], 80, color=ACCENT, s=200, marker="*",
                       zorder=6, edgecolors="white", linewidths=1, label="Mushir Alam (target)" if _ == ma.index[0] else "")
            ax.annotate(f"MA {r['Product_Type']}", (r["Price_CAD"], 80),
                        color=ACCENT, fontsize=6.5, fontweight="bold",
                        xytext=(4,4), textcoords="offset points")

        ax.set_xlabel("Price (CAD)"); ax.set_ylabel("Est. Monthly Units Sold")
        ax.set_title("Competitive Positioning Map\n(★ = Mushir Alam target position)", fontweight="bold")
        handles, labels = ax.get_legend_handles_labels()
        unique = dict(zip(labels, handles))
        ax.legend(unique.values(), unique.keys(), fontsize=7.5)
        st.pyplot(fig, use_container_width=True); plt.close()

    with col2:
        st.markdown("#### Pricing Gap Analysis")
        st.markdown("""
Mushir Alam's pricing sits in a **strategically underserved position**:

| Market Level | Avg Price | Authenticity |
|---|---|---|
| Mass Market (Amazon) | ~$46 | ❌ Generic |
| **Mushir Alam** | **~$109 avg** | **✅ Authentic Saudi** |
| Local Specialists | ~$70 | ✅ Authentic but limited range |
| Mid Market (Sephora) | ~$160 | ⚠️ Western oud blends |
| Luxury | $400–700 | ✅ Premium |

**The gap:** Consumers wanting **authentic, Saudi-origin oud and attar** at non-luxury prices currently have almost nowhere to go in Canada.

That is exactly where Mushir Alam wins.
        """)
        st.success("✅ **Recommendation:** Lead with authenticity and Saudi provenance as the core differentiator. Position above Amazon mass market, below luxury — the gap is real and underserved.")

# ── TAB 5: REVENUE + ENTRY ────────────────────────────────────────────────────
with tabs[4]:
    st.markdown("### Revenue Projection & Entry Strategy")
    col1, col2 = st.columns(2)

    with col1:
        fig, ax = plt.subplots(figsize=(7, 4))
        bars = ax.bar(revenue["Year"], revenue["Revenue_CAD_M"],
                      color=GOLD, edgecolor="white")
        for bar, row in zip(bars, revenue.itertuples()):
            ax.text(bar.get_x()+bar.get_width()/2, bar.get_height()+0.01,
                    f"${row.Revenue_CAD_M:.2f}M\n({row.Customers:,} cust.)",
                    ha="center", fontsize=8.5, fontweight="bold")
        ax.set_ylabel("Revenue (CAD Millions)")
        ax.set_title("5-Year Revenue Projection", fontweight="bold")
        ax.set_ylim(0, revenue["Revenue_CAD_M"].max()*1.3)
        st.pyplot(fig, use_container_width=True); plt.close()

    with col2:
        entry_pivot = entry.pivot(index="Channel", columns="City_Region", values="Score")
        fig, ax = plt.subplots(figsize=(7, 3.5))
        sns.heatmap(entry_pivot, annot=True, fmt=".0f", cmap="YlOrRd", ax=ax,
                    linewidths=0.5, linecolor="white", vmin=1, vmax=5,
                    annot_kws={"fontsize":12,"fontweight":"bold"})
        ax.set_title("Entry Channel × City Score (1=Low, 5=High)", fontweight="bold", fontsize=10)
        ax.set_xlabel(""); ax.set_ylabel("")
        plt.xticks(rotation=20, ha="right", fontsize=8)
        plt.yticks(rotation=0, fontsize=8)
        st.pyplot(fig, use_container_width=True); plt.close()

    st.markdown("---")
    st.markdown("### 📋 Recommended 3-Phase Entry Plan")
    phases = [
        ("Phase 1 — Year 1: E-Commerce Launch", ACCENT,
         "Launch Shopify Canada store. Target Toronto/GTA, Calgary, Edmonton via Instagram, TikTok (Arabic content). "
         "Start with attars + bakhoor (highest diaspora demand, easiest shipping). "
         "Estimated: ~480 customers, ~$290K revenue."),
        ("Phase 2 — Year 2: Pop-Ups & Community Presence", GOLD,
         "Attend Eid bazaars, Islamic conventions, South Asian cultural festivals across GTA and Calgary. "
         "Build brand recognition and trust in person. Begin wholesale conversations with halal grocers and ethnic retailers."),
        ("Phase 3 — Year 3+: Permanent Retail", BLUE,
         "Open a flagship in Brampton or Mississauga (highest Muslim density in Canada). "
         "Expand spray EDP line to attract Premium Explorer segment. "
         "Projected: ~3,700 customers, ~$2.2M revenue by Year 5."),
    ]
    for title, color, desc in phases:
        st.markdown(f'<div class="rec-box" style="border-left-color:{color}"><b>{title}</b><br><br>{desc}</div>',
                    unsafe_allow_html=True)

    st.markdown("---")
    st.caption("Analysis by Khalid Wasim Mushir · Computer Science & IT, George Brown College · Data sources: Statistics Canada 2021, IBISWorld, Statista, Google Trends")
