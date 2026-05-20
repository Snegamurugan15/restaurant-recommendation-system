# Restaurant Recommendation System

This project is a Yelp-style restaurant recommendation engine built from the full coursework folder under `BDA term 1/Projects Term 1/Nikhil Shah`. The original work included EDA notebooks, a Streamlit recommendation app, raw Yelp business data, processed review tables, and a category-feature matrix for KNN modeling.

The public GitHub version now preserves the original project code and adds a cleaner Dash implementation for portfolio review. The large raw Yelp files are represented with samples and documentation so the repository stays usable on GitHub.

## Original Project Material Included

- `original_project/codes/Restaurant_recommendation_system.py` - original Streamlit recommendation app.
- `original_project/codes/Restaurant_recommendations_with_EDA.ipynb` - original EDA and model-building notebook.
- `original_project/docs/Restaurant_recommendations_with_EDA.pdf` - exported notebook/report reference.
- `original_project/ORIGINAL_README.txt` - original run notes from the coursework folder.
- `data/result_df.csv` - original processed feature matrix used for category-based KNN recommendations.

## Clean Portfolio Implementation

- `dash_app.py` - Dash app using KNN-style structured similarity and TF-IDF review-theme similarity.
- `data/restaurants_sample.csv` - compact curated sample for running the Dash app.
- `data/samples/` - sampled versions of the original full Yelp/processed data files.

## Recommendation Logic

The original project used two recommendation signals:

1. **Category similarity:** restaurant category indicators are converted into a feature matrix and searched with KNN.
2. **Review-text similarity:** user text is matched against aggregated review text using TF-IDF and nearest-neighbor similarity.

The Dash version keeps the same idea in a cleaner, smaller interface so reviewers can run it quickly. The original Streamlit app and EDA notebook are retained for traceability.

## Run Dash App

```powershell
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
python dash_app.py
```

## Running the Original App

The original Streamlit app expects the full processed data folder layout:

```text
Homan/
  codes/
  processed data/
  raw data/
```

Because the largest raw file is over 100 MB, the full raw dataset is not committed. Recreate the original folder locally from the Yelp dataset, then run:

```powershell
streamlit run original_project/codes/Restaurant_recommendation_system.py
```

## Portfolio Note

This repo is intentionally a hybrid: it preserves the original coursework code and notebook, while also adding a cleaner Dash app that demonstrates the recommendation logic in a professional, runnable form.
