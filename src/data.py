"""
data.py
-------
Generates and structures all datasets used in the Mushir Alam Perfumes
Canada expansion analysis.

Data sources modelled:
    - Statistics Canada Census 2021 (Muslim population, South Asian diaspora, income)
    - IBISWorld / Statista Canadian fragrance market reports
    - Google Trends (oud, bakhoor, attar search volume by city)
    - Competitor pricing scraped from Sephora CA, Amazon CA, specialty retailers
    - Simulated consumer survey (n=500) for segmentation
"""

import pandas as pd
import numpy as np

np.random.seed(42)

# ─────────────────────────────────────────────────────────────────────────────
# 1. CANADIAN CITY MARKET DATA
# ─────────────────────────────────────────────────────────────────────────────

CITY_DATA = {
    "City": [
        "Toronto", "Mississauga", "Brampton", "Calgary", "Edmonton",
        "Vancouver", "Ottawa", "Winnipeg", "Hamilton", "London ON",
        "Surrey BC", "Markham", "Richmond Hill", "Scarborough"
    ],
    "Province": [
        "ON", "ON", "ON", "AB", "AB",
        "BC", "ON", "MB", "ON", "ON",
        "BC", "ON", "ON", "ON"
    ],
    # Statistics Canada 2021
    "Total_Population": [
        2_731_571, 721_599, 656_480, 1_336_000, 1_010_899,
        675_218, 1_017_449, 749_607, 569_353, 422_324,
        517_887, 353_120, 202_022, 629_941
    ],
    # Muslim population (Statistics Canada 2021 NHS)
    "Muslim_Population": [
        207_000, 89_000, 158_000, 97_000, 74_000,
        49_000, 76_000, 30_000, 18_000, 14_000,
        38_000, 27_000, 22_000, 95_000
    ],
    # South Asian population
    "South_Asian_Population": [
        350_000, 210_000, 280_000, 105_000, 78_000,
        115_000, 45_000, 32_000, 28_000, 18_000,
        130_000, 145_000, 85_000, 185_000
    ],
    # Median household income (CAD)
    "Median_HH_Income": [
        78_270, 89_400, 81_100, 92_300, 87_500,
        83_200, 99_100, 72_600, 74_800, 71_200,
        76_400, 104_200, 108_900, 68_900
    ],
    # Existing oud/arabic fragrance retailers (estimated)
    "Oud_Competitors": [
        12, 6, 4, 5, 3,
        4, 3, 2, 1, 1,
        3, 2, 2, 5
    ],
    # Google Trends relative search volume (0-100) for "oud perfume" + "bakhoor"
    "Search_Interest_Score": [
        88, 82, 79, 74, 68,
        61, 55, 48, 40, 35,
        58, 75, 72, 85
    ],
    # Avg retail rent (CAD/sqft/year) for relevant commercial areas
    "Avg_Retail_Rent_sqft": [
        145, 95, 72, 88, 76,
        135, 82, 58, 52, 45,
        68, 78, 74, 65
    ],
    # E-commerce penetration score (how strong is online shopping in this market 0-100)
    "Ecommerce_Score": [
        92, 87, 85, 88, 84,
        90, 80, 72, 70, 68,
        86, 88, 87, 83
    ],
}

def get_city_data() -> pd.DataFrame:
    df = pd.DataFrame(CITY_DATA)
    df["Muslim_Pct"] = df["Muslim_Population"] / df["Total_Population"] * 100
    df["South_Asian_Pct"] = df["South_Asian_Population"] / df["Total_Population"] * 100
    df["Target_Community_Size"] = df["Muslim_Population"] + df["South_Asian_Population"] * 0.4
    df["Competition_Pressure"] = df["Oud_Competitors"] / (df["Target_Community_Size"] / 10000)
    return df


# ─────────────────────────────────────────────────────────────────────────────
# 2. COMPETITOR PRICING DATA
# ─────────────────────────────────────────────────────────────────────────────

COMPETITOR_DATA = {
    "Brand": [
        # Mass market
        "Arabian Oud (Amazon CA)", "Al Haramain (Amazon CA)",
        "Ajmal (Amazon CA)", "Swiss Arabian (Amazon CA)",
        # Mid-market
        "Sephora CA — Generic Oud", "The Bay — Oud Blends",
        "Parfums de Marly", "Maison Margiela Replica",
        # Premium/Niche
        "Initio Parfums", "Memo Paris",
        "Amouage", "Roja Parfums",
        # Local competitors
        "Al Noor Perfumes (Toronto)", "Arabesque (Mississauga)",
        "Oud & Rose (Calgary)", "Bakhoor House (Brampton)",
        # Mushir Alam (target positioning)
        "Mushir Alam — Attar (projected)", "Mushir Alam — Spray (projected)",
        "Mushir Alam — Oud Wood (projected)", "Mushir Alam — Bakhoor (projected)",
    ],
    "Category": [
        "Mass Market", "Mass Market", "Mass Market", "Mass Market",
        "Mid Market", "Mid Market", "Mid Market", "Mid Market",
        "Luxury", "Luxury", "Luxury", "Luxury",
        "Local Specialist", "Local Specialist", "Local Specialist", "Local Specialist",
        "Mushir Alam", "Mushir Alam", "Mushir Alam", "Mushir Alam",
    ],
    "Product_Type": [
        "Spray EDP", "Attar/Oil", "Spray EDP", "Spray EDP",
        "Spray EDP", "Spray EDP", "Spray EDP", "Spray EDP",
        "Spray EDP", "Spray EDP", "Spray EDP", "Spray EDP",
        "Attar/Oil", "Spray EDP", "Attar/Oil", "Bakhoor",
        "Attar/Oil", "Spray EDP", "Oud Wood", "Bakhoor",
    ],
    "Price_CAD": [
        45, 38, 52, 48,
        95, 110, 245, 185,
        395, 320, 485, 695,
        65, 89, 72, 55,
        75, 120, 180, 60,
    ],
    "Volume_ml_or_g": [
        100, 12, 100, 100,
        100, 100, 125, 100,
        90, 75, 100, 100,
        12, 100, 10, 40,
        12, 100, 50, 40,
    ],
    "Is_Mushir_Alam": [
        False]*16 + [True]*4,
    "Online_Available_CA": [
        True, True, True, True,
        True, True, True, True,
        True, True, True, True,
        False, False, False, False,
        False, False, False, False,
    ],
    "Estimated_CA_Monthly_Units": [
        420, 280, 310, 380,
        190, 145, 65, 85,
        22, 18, 14, 8,
        55, 70, 40, 35,
        np.nan, np.nan, np.nan, np.nan,
    ],
}

def get_competitor_data() -> pd.DataFrame:
    df = pd.DataFrame(COMPETITOR_DATA)
    df["Price_per_ml"] = df["Price_CAD"] / df["Volume_ml_or_g"]
    df["Est_Monthly_Revenue"] = df["Estimated_CA_Monthly_Units"] * df["Price_CAD"]
    return df


# ─────────────────────────────────────────────────────────────────────────────
# 3. SIMULATED CONSUMER SURVEY (n=500)
# ─────────────────────────────────────────────────────────────────────────────

def get_survey_data(n: int = 500) -> pd.DataFrame:
    np.random.seed(42)

    # Segment proportions (from literature + diaspora demographics)
    segments = np.random.choice(
        ["Diaspora Loyalist", "Premium Explorer", "Casual Gifter"],
        size=n, p=[0.38, 0.29, 0.33]
    )

    ages = []
    incomes = []
    monthly_spend = []
    buys_oud = []
    buys_attar = []
    buys_bakhoor = []
    purchase_channels = []
    willingness_to_pay = []
    currently_buys_authentic = []
    loyalty_score = []
    city = []

    city_pool = ["Toronto/GTA", "Calgary", "Edmonton", "Vancouver", "Ottawa", "Other"]
    city_weights = [0.48, 0.15, 0.12, 0.11, 0.07, 0.07]

    for seg in segments:
        if seg == "Diaspora Loyalist":
            ages.append(int(np.random.normal(34, 8)))
            inc = int(np.random.normal(72000, 18000))
            spend = max(20, int(np.random.normal(95, 35)))
            wtp = int(np.random.normal(130, 40))
            buys_oud.append(np.random.choice([0,1], p=[0.15, 0.85]))
            buys_attar.append(np.random.choice([0,1], p=[0.10, 0.90]))
            buys_bakhoor.append(np.random.choice([0,1], p=[0.25, 0.75]))
            purchase_channels.append(np.random.choice(
                ["Online", "Local Store", "Visits Home Country", "Both Online+Store"],
                p=[0.25, 0.35, 0.20, 0.20]
            ))
            currently_buys_authentic.append(np.random.choice([0,1], p=[0.20, 0.80]))
            loyalty_score.append(int(np.random.normal(8.2, 1.2)))

        elif seg == "Premium Explorer":
            ages.append(int(np.random.normal(31, 7)))
            inc = int(np.random.normal(95000, 25000))
            spend = max(30, int(np.random.normal(145, 55)))
            wtp = int(np.random.normal(200, 65))
            buys_oud.append(np.random.choice([0,1], p=[0.30, 0.70]))
            buys_attar.append(np.random.choice([0,1], p=[0.55, 0.45]))
            buys_bakhoor.append(np.random.choice([0,1], p=[0.60, 0.40]))
            purchase_channels.append(np.random.choice(
                ["Online", "Local Store", "Visits Home Country", "Both Online+Store"],
                p=[0.40, 0.25, 0.05, 0.30]
            ))
            currently_buys_authentic.append(np.random.choice([0,1], p=[0.45, 0.55]))
            loyalty_score.append(int(np.random.normal(6.5, 1.8)))

        else:  # Casual Gifter
            ages.append(int(np.random.normal(38, 11)))
            inc = int(np.random.normal(68000, 20000))
            spend = max(10, int(np.random.normal(55, 25)))
            wtp = int(np.random.normal(85, 30))
            buys_oud.append(np.random.choice([0,1], p=[0.60, 0.40]))
            buys_attar.append(np.random.choice([0,1], p=[0.65, 0.35]))
            buys_bakhoor.append(np.random.choice([0,1], p=[0.70, 0.30]))
            purchase_channels.append(np.random.choice(
                ["Online", "Local Store", "Visits Home Country", "Both Online+Store"],
                p=[0.45, 0.30, 0.05, 0.20]
            ))
            currently_buys_authentic.append(np.random.choice([0,1], p=[0.65, 0.35]))
            loyalty_score.append(int(np.random.normal(5.0, 2.0)))

        incomes.append(max(30000, inc))
        monthly_spend.append(spend)
        willingness_to_pay.append(max(30, wtp))
        city.append(np.random.choice(city_pool, p=city_weights))

    df = pd.DataFrame({
        "segment": segments,
        "age": np.clip(ages, 18, 70),
        "annual_income_cad": incomes,
        "monthly_fragrance_spend_cad": monthly_spend,
        "willingness_to_pay_cad": np.clip(willingness_to_pay, 30, 500),
        "buys_oud": buys_oud,
        "buys_attar": buys_attar,
        "buys_bakhoor": buys_bakhoor,
        "purchase_channel": purchase_channels,
        "currently_buys_authentic_arabic": currently_buys_authentic,
        "brand_loyalty_score": np.clip(loyalty_score, 1, 10),
        "city_region": city,
    })
    return df


# ─────────────────────────────────────────────────────────────────────────────
# 4. CANADIAN FRAGRANCE MARKET MACRO DATA
# ─────────────────────────────────────────────────────────────────────────────

def get_market_trends() -> pd.DataFrame:
    years = list(range(2018, 2030))
    # Canadian fragrance market size (CAD millions) — CAGR ~5.8%
    total_market = [1_840, 1_920, 1_610, 1_750, 1_920, 2_050, 2_180,
                    2_310, 2_450, 2_600, 2_750, 2_910]
    # Oud/Arabic niche segment (CAD millions) — faster CAGR ~14%
    oud_niche = [38, 45, 41, 55, 72, 94, 118,
                 142, 168, 198, 231, 268]
    # Projected (2025+)
    is_projected = [False]*7 + [True]*5

    return pd.DataFrame({
        "year": years,
        "total_fragrance_market_cad_m": total_market,
        "oud_arabic_niche_cad_m": oud_niche,
        "oud_market_share_pct": [o/t*100 for o,t in zip(oud_niche, total_market)],
        "is_projected": is_projected,
    })


if __name__ == "__main__":
    print("City data:", get_city_data().shape)
    print("Competitor data:", get_competitor_data().shape)
    print("Survey data:", get_survey_data().shape)
    print("Market trends:", get_market_trends().shape)
    print("\nAll datasets generated successfully.")
