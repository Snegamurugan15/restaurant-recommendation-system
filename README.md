# Restaurant Recommendation System

This project is a Yelp-style restaurant recommendation engine. The original coursework used processed business and review tables, KNN over restaurant categories, and TF-IDF similarity over review text. This cleaned version keeps the original Streamlit script as a reference, but the primary portfolio app is now implemented in Dash.

## Recommendation Logic

The app combines two signals:

- **Structured similarity:** one-hot encoded city and cuisine preferences are passed into a nearest-neighbor model.
- **Text similarity:** the user's review-theme input is compared against restaurant review themes with TF-IDF and cosine similarity.

The final ranking prioritizes restaurants that match the selected city, cuisine, minimum rating, and review language.

## Files

- `dash_app.py` - professional Dash dashboard and recommendation interface.
- `src/original_streamlit_app.py` - original project app preserved for traceability.
- `data/restaurants_sample.csv` - compact public sample for the Dash implementation.
- `data/result_df_original_sample.csv` - selected original processed feature table.

## Run

```powershell
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
python dash_app.py
```

## Portfolio Note

Large Yelp raw JSON files and heavyweight processed review tables are not committed. The repository focuses on the recommendation logic and a runnable interface rather than raw data volume.
