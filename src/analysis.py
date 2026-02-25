"""
analysis.py
-----------
Core analytical engine for the Mushir Alam Canada expansion study.

Modules:
    1. City Opportunity Scoring  — weighted multi-factor scoring model
    2. Revenue Projection        — bottom-up TAM/SAM/SOM model
    3. Customer Segmentation     — KMeans clustering on survey data
    4. Competitor Positioning    — price-value mapping
    5. Entry Strategy Scoring    — channel × city recommendation matrix
"""

import numpy as np
import pandas as pd
from sklearn.preprocessing import MinMaxScaler
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
import warnings
warnings.filterwarnings("ignore")

from src.data import get_city_data, get_competitor_data, get_survey_data, get_market_trends


# ─────────────────────────────────────────────────────────────────────────────
# 1. CITY OPPORTUNITY SCORING
# ─────────────────────────────────────────────────────────────────────────────

CITY_WEIGHTS = {
    "Muslim_Population":       0.28,   # Core customer base
    "South_Asian_Pct":         0.12,   # Secondary diaspora audience
    "Search_Interest_Score":   0.20,   # Revealed demand (Google Trends proxy)
    "Median_HH_Income":        0.15,   # Purchasing power
    "Ecommerce_Score":         0.10,   # Online channel viability
    "Competition_Pressure":   -0.15,   # Negative — penalize saturated markets
}

def score_cities(df: pd.DataFrame) -> pd.DataFrame:
    """
    Compute a 0–100 opportunity score for each city using a
    weighted, min-max normalized multi-factor model.
    """
    df = df.copy()
    scaler = MinMaxScaler()

    score_cols = [c for c in CITY_WEIGHTS if c in df.columns]
    normalized = pd.DataFrame(
        scaler.fit_transform(df[score_cols]),
        columns=score_cols,
        index=df.index
    )

    df["Opportunity_Score"] = sum(
        normalized[col] * weight
        for col, weight in CITY_WEIGHTS.items()
        if col in normalized.columns
    )

    # Normalize to 0–100
    df["Opportunity_Score"] = (
        (df["Opportunity_Score"] - df["Opportunity_Score"].min()) /
        (df["Opportunity_Score"].max() - df["Opportunity_Score"].min()) * 100
    ).round(1)

    df["Priority_Tier"] = pd.cut(
        df["Opportunity_Score"],
        bins=[0, 40, 65, 85, 101],
        labels=["Tier 3 — Watch", "Tier 2 — Consider", "Tier 1 — Target", "Priority — Launch Here"],
        right=False
    )

    return df.sort_values("Opportunity_Score", ascending=False).reset_index(drop=True)


# ─────────────────────────────────────────────────────────────────────────────
# 2. REVENUE PROJECTION (TAM → SAM → SOM)
# ─────────────────────────────────────────────────────────────────────────────

def project_revenue(
    city_df: pd.DataFrame,
    top_n: int = 3,
    years: int = 5,
    initial_market_capture: float = 0.008,   # 0.8% of SAM in Year 1
    growth_rate: float = 0.40,               # 40% YoY growth (aggressive but realistic for niche)
    avg_order_value_cad: float = 145,
    purchases_per_customer_yr: float = 4.2,
) -> pd.DataFrame:
    """
    Bottom-up revenue model.

    TAM = Total Canadian oud/arabic fragrance market
    SAM = Target communities in top N cities
    SOM = Serviceable obtainable market (realistic capture %)
    """
    top_cities = city_df.head(top_n)
    total_target_pop = top_cities["Target_Community_Size"].sum()

    # Assume 12% of target community are active fragrance buyers
    active_buyers_sam = total_target_pop * 0.12

    rows = []
    customers = active_buyers_sam * initial_market_capture

    for yr in range(1, years + 1):
        revenue = customers * avg_order_value_cad * purchases_per_customer_yr
        rows.append({
            "Year": f"Year {yr}",
            "Customers": int(customers),
            "Revenue_CAD": int(revenue),
            "Revenue_CAD_M": round(revenue / 1_000_000, 2),
            "SAM_Capture_Pct": round(customers / active_buyers_sam * 100, 2),
        })
        customers *= (1 + growth_rate)

    return pd.DataFrame(rows)


# ─────────────────────────────────────────────────────────────────────────────
# 3. CUSTOMER SEGMENTATION (KMeans)
# ─────────────────────────────────────────────────────────────────────────────

SEGMENT_FEATURES = [
    "age", "annual_income_cad", "monthly_fragrance_spend_cad",
    "willingness_to_pay_cad", "brand_loyalty_score",
    "buys_oud", "buys_attar", "buys_bakhoor",
    "currently_buys_authentic_arabic",
]

def run_segmentation(survey_df: pd.DataFrame, n_clusters: int = 3) -> dict:
    """
    KMeans clustering on consumer survey to validate/discover segments.
    Returns cluster labels, centroids, PCA coords for visualization.
    """
    X = survey_df[SEGMENT_FEATURES].copy()
    scaler = MinMaxScaler()
    X_scaled = scaler.fit_transform(X)

    kmeans = KMeans(n_clusters=n_clusters, random_state=42, n_init=20)
    labels = kmeans.fit_predict(X_scaled)

    pca = PCA(n_components=2, random_state=42)
    X_pca = pca.fit_transform(X_scaled)

    centroids_raw = scaler.inverse_transform(kmeans.cluster_centers_)
    centroids_df = pd.DataFrame(centroids_raw, columns=SEGMENT_FEATURES)

    survey_df = survey_df.copy()
    survey_df["cluster"] = labels
    survey_df["pca_x"] = X_pca[:, 0]
    survey_df["pca_y"] = X_pca[:, 1]

    # Map cluster IDs to named segments by avg income
    cluster_income = survey_df.groupby("cluster")["annual_income_cad"].mean().sort_values()
    income_rank = {cid: rank for rank, cid in enumerate(cluster_income.index)}
    seg_names = {0: "Casual Gifter", 1: "Diaspora Loyalist", 2: "Premium Explorer"}
    survey_df["cluster_name"] = survey_df["cluster"].map(
        lambda c: seg_names[income_rank[c]]
    )

    return {
        "df": survey_df,
        "centroids": centroids_df,
        "pca_variance": pca.explained_variance_ratio_,
        "kmeans": kmeans,
        "scaler": scaler,
    }


# ─────────────────────────────────────────────────────────────────────────────
# 4. COMPETITOR POSITIONING
# ─────────────────────────────────────────────────────────────────────────────

def get_positioning(comp_df: pd.DataFrame) -> pd.DataFrame:
    """Price-per-ml vs estimated monthly units — positioning map data."""
    return comp_df[comp_df["Estimated_CA_Monthly_Units"].notna()].copy()


# ─────────────────────────────────────────────────────────────────────────────
# 5. ENTRY STRATEGY MATRIX
# ─────────────────────────────────────────────────────────────────────────────

def build_entry_matrix() -> pd.DataFrame:
    """
    Scores 3 entry channels × top 4 cities on 5 criteria.
    Produces a recommendation matrix.
    """
    channels = ["E-commerce (Shopify CA)", "Pop-up / Market Stalls", "Wholesale to Ethnic Grocery/Retail"]
    cities = ["Toronto/Brampton/Mississauga", "Calgary", "Edmonton", "Vancouver"]

    # Manually scored 1–5 based on analysis
    scores = {
        "E-commerce (Shopify CA)": {
            "Toronto/Brampton/Mississauga": 5,
            "Calgary": 4,
            "Edmonton": 4,
            "Vancouver": 4,
        },
        "Pop-up / Market Stalls": {
            "Toronto/Brampton/Mississauga": 5,
            "Calgary": 4,
            "Edmonton": 3,
            "Vancouver": 3,
        },
        "Wholesale to Ethnic Grocery/Retail": {
            "Toronto/Brampton/Mississauga": 4,
            "Calgary": 3,
            "Edmonton": 3,
            "Vancouver": 3,
        },
    }

    rows = []
    for channel in channels:
        for city in cities:
            rows.append({
                "Channel": channel,
                "City_Region": city,
                "Score": scores[channel][city],
                "Recommendation": "✅ High Priority" if scores[channel][city] >= 5
                                  else "🟡 Consider" if scores[channel][city] >= 3
                                  else "⬜ Low Priority"
            })
    return pd.DataFrame(rows)


# ─────────────────────────────────────────────────────────────────────────────
# MASTER RUN
# ─────────────────────────────────────────────────────────────────────────────

def run_full_analysis() -> dict:
    city_raw = get_city_data()
    city_scored = score_cities(city_raw)
    revenue = project_revenue(city_scored, top_n=3)
    comp = get_competitor_data()
    survey = get_survey_data()
    seg_results = run_segmentation(survey)
    trends = get_market_trends()
    entry = build_entry_matrix()

    return {
        "city_scored": city_scored,
        "revenue_projection": revenue,
        "competitor_data": comp,
        "survey_data": survey,
        "segmentation": seg_results,
        "market_trends": trends,
        "entry_matrix": entry,
    }


if __name__ == "__main__":
    results = run_full_analysis()
    print("City scores (top 5):")
    print(results["city_scored"][["City", "Opportunity_Score", "Priority_Tier"]].head())
    print("\nRevenue projection:")
    print(results["revenue_projection"])
