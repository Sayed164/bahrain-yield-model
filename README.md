# Bahrain Property Price & Rental Yield Model

What drives residential property prices in Bahrain, and where are gross rental yields highest?

This repo collects sale and rent listings for apartments and villas across 8–10 areas, models price per m² (a hedonic regression plus LightGBM with SHAP), maps gross rental yields by area in a Streamlit dashboard, and publishes a 2-page *Bahrain Residential Market Snapshot*.

> **Status:** work in progress, setting up the repo and collecting data.

## Repo layout

| Path | What goes there |
|---|---|
| `data/raw/` | Dated listing snapshots, exactly as collected (`<type>_<sale|rent>_<YYYY-MM-DD>.csv`) |
| `data/clean/` | Cleaned, deduplicated data produced by `src/clean.py` |
| `notebooks/` | EDA and modelling notebooks |
| `src/` | Reusable Python code (cleaning, features, models) |
| `app.py` | Streamlit dashboard |
| `report/` | The market snapshot PDF and its charts |

## Getting started

```bash
git clone https://github.com/Sayed164/bahrain-yield-model.git
cd bahrain-yield-model
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

## Caveats

- Listings are **asking prices**, not transaction prices.
- Each listing site's terms of use are checked before data is collected or published.
- Areas with fewer than 15 listings in a cell are flagged as low-confidence.

## Coming soon

Method, model accuracy (MAPE), data dictionary, and links to the live dashboard and the market snapshot PDF.

## Author

Mohammed Al Alawi · [LinkedIn](https://www.linkedin.com/in/mohammed-al-alawi-797018236)
