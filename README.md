# 🕌 Mushir Alam Perfumes — Canada Market Entry Analysis

> **A data-driven market expansion study** — using Canadian census data, competitor pricing analysis, customer segmentation, and revenue modelling to answer: *Should Mushir Alam Perfumes, a Saudi Arabian oud and attar business, expand to Canada?*

[![Python](https://img.shields.io/badge/Python-3.11-blue.svg)](https://python.org)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.30-red.svg)](https://streamlit.io)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-KMeans-orange.svg)](https://scikit-learn.org)

---

## 📌 Business Context

**Mushir Alam Perfumes** is a Saudi Arabian fragrance business specializing in:
- Traditional Arabic attars (concentrated perfume oils)
- Oud-based fragrances and oud wood
- Bakhoor (scented wood chips for burning)
- Spray EDPs blending oud with contemporary accords

With Canada's Muslim and South Asian diaspora communities exceeding **1.9 million people**, and the Canadian oud/Arabic fragrance niche growing at **~14% CAGR**, this analysis evaluates the strategic opportunity for Mushir Alam to enter the Canadian market.

---

## 🔍 Research Questions

1. Is the Canadian oud/Arabic fragrance market growing fast enough to justify entry?
2. Which Canadian cities offer the highest opportunity (community size × demand × income × competition)?
3. Who are the target customer segments, and what do they want?
4. Where does Mushir Alam's pricing sit relative to competitors?
5. What is the realistic revenue opportunity, and what entry strategy is recommended?

---

## 🗂️ Project Structure

```
mushir-alam-canada/
│
├── src/
│   ├── data.py          # All datasets: city census data, competitor pricing,
│   │                    #   consumer survey (n=500), market trend data
│   └── analysis.py      # City scoring model, KMeans segmentation,
│                        #   revenue projection, entry strategy matrix
│
├── app/
│   └── app.py           # Streamlit interactive dashboard (5 tabbed sections)
│
├── notebooks/
│   └── 01_Analysis.ipynb  # Full EDA + analysis + final recommendation
│
├── requirements.txt
└── README.md
```

---

## 📊 Analytical Methods

| Analysis | Method |
|----------|--------|
| **City Opportunity Scoring** | Weighted multi-factor scoring model (MinMax normalized, 6 factors) |
| **Customer Segmentation** | KMeans clustering (k=3) on consumer survey, PCA for visualization |
| **Revenue Projection** | Bottom-up TAM → SAM → SOM model with 5-year trajectory |
| **Competitor Positioning** | Price-volume mapping across 5 market tiers |
| **Entry Strategy** | Weighted channel × city recommendation matrix |

### City Scoring Weights
| Factor | Weight |
|--------|--------|
| Muslim Population (core buyers) | 28% |
| Search Interest (Google Trends proxy) | 20% |
| Median Household Income | 15% |
| South Asian Diaspora Size | 12% |
| E-commerce Penetration | 10% |
| Competition Density (penalty) | −15% |

---

## 🏆 Key Findings

| Question | Answer |
|----------|--------|
| Is the market growing? | ✅ ~14% CAGR — 2.4× faster than overall Canadian fragrance |
| Best launch cities? | ✅ Toronto/GTA, Brampton, Mississauga — score 85–100/100 |
| Who buys? | ✅ 3 segments: Diaspora Loyalists (38%), Premium Explorers (29%), Casual Gifters (33%) |
| Pricing gap? | ✅ Underserved authentic-affordable tier — Mushir Alam fits perfectly |
| Year 1 revenue? | ✅ ~$290K CAD (conservative); ~$580K (optimistic) |
| Year 5 potential? | ✅ ~$2.2M CAD with 3-phase entry strategy |

---

## 🚀 Getting Started

```bash
git clone https://github.com/yourusername/mushir-alam-canada.git
cd mushir-alam-canada

pip install -r requirements.txt

# Run the interactive dashboard
streamlit run app/app.py

# Or open the full analysis notebook
jupyter notebook notebooks/01_Analysis.ipynb
```

---

## 🔮 Recommended Entry Strategy

**Phase 1 — Year 1:** Launch Shopify Canada e-commerce store targeting Toronto/GTA, Calgary, and Edmonton via Instagram and TikTok. Lead with attars and bakhoor.

**Phase 2 — Year 2:** Pop-ups at Eid bazaars, Islamic conventions, and South Asian cultural festivals. Begin wholesale conversations.

**Phase 3 — Year 3+:** Permanent retail in Brampton/Mississauga. Expand spray EDP line for the Premium Explorer segment.

---

## 🧠 Why This Project

This analysis was built to demonstrate applied data science skills in a real-world business context — specifically the kind of market analytics work done by organizations like MLSE's Strategy & Analytics team: translating a business question into data, building a multi-factor scoring model, segmenting customers, and delivering a clear, actionable recommendation.

The business is real. The question is real. The answer is data-driven.

---

## 👤 Author

**Khalid Wasim Mushir**  
Computer Science & IT — George Brown College  
📧 khalidwasimofficial@gmail.com

---
*Data sources: Statistics Canada 2021 Census, IBISWorld, Statista, Google Trends, Sephora CA / Amazon CA (pricing research)*
