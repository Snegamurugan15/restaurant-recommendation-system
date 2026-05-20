import pandas as pd
import plotly.express as px
from dash import Dash, Input, Output, dash_table, dcc, html
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.neighbors import NearestNeighbors
from sklearn.preprocessing import OneHotEncoder


df = pd.read_csv("data/restaurants_sample.csv")
app = Dash(__name__)
app.title = "Restaurant Recommendation System"

app.layout = html.Div(
    style={"fontFamily": "Segoe UI, sans-serif", "margin": "32px", "maxWidth": "1180px"},
    children=[
        html.H1("Restaurant Recommendation System"),
        html.P("Dash implementation of the original Yelp-style KNN and review-text recommendation workflow."),
        html.Div(
            style={"display": "grid", "gridTemplateColumns": "1fr 1fr 1fr", "gap": "12px"},
            children=[
                dcc.Dropdown(sorted(df["city"].unique()), sorted(df["city"].unique())[0], id="city"),
                dcc.Dropdown(sorted(df["cuisine"].unique()), sorted(df["cuisine"].unique())[0], id="cuisine"),
                dcc.Slider(3, 5, 0.1, value=4.0, id="rating"),
            ],
        ),
        dcc.Input(
            id="review-text",
            value="fresh lunch friendly service",
            style={"width": "100%", "padding": "10px", "marginTop": "16px"},
        ),
        dcc.Graph(id="rating-chart"),
        html.H3("Recommendations"),
        dash_table.DataTable(id="recommendations", page_size=10, style_table={"overflowX": "auto"}),
    ],
)


def recommend(city, cuisine, min_rating, review_text):
    encoder = OneHotEncoder(handle_unknown="ignore")
    X_cat = encoder.fit_transform(df[["city", "cuisine"]])
    nn = NearestNeighbors(n_neighbors=min(20, len(df))).fit(X_cat)
    query_cat = pd.DataFrame([{"city": city, "cuisine": cuisine}])
    _, indices = nn.kneighbors(encoder.transform(query_cat))
    candidates = df.iloc[indices[0]].copy()
    vectorizer = TfidfVectorizer()
    text_matrix = vectorizer.fit_transform(candidates["review_theme"])
    query_vec = vectorizer.transform([review_text])
    candidates["text_similarity"] = cosine_similarity(query_vec, text_matrix).ravel()
    candidates = candidates[candidates["stars"] >= min_rating]
    return candidates.sort_values(["text_similarity", "stars", "review_count"], ascending=False)


@app.callback(
    Output("recommendations", "data"),
    Output("recommendations", "columns"),
    Output("rating-chart", "figure"),
    Input("city", "value"),
    Input("cuisine", "value"),
    Input("rating", "value"),
    Input("review-text", "value"),
)
def update(city, cuisine, min_rating, review_text):
    recs = recommend(city, cuisine, min_rating, review_text)
    cols = ["business_id", "name", "city", "cuisine", "stars", "review_count", "review_theme", "text_similarity"]
    chart = px.scatter(
        df,
        x="review_count",
        y="stars",
        color="cuisine",
        hover_name="name",
        title="Restaurant Rating Landscape",
    )
    return recs[cols].round(3).to_dict("records"), [{"name": c, "id": c} for c in cols], chart


if __name__ == "__main__":
    app.run(debug=True)
