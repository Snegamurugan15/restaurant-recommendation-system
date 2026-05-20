import streamlit as st
import pandas as pd
import plotly.express as px
from sklearn.neighbors import NearestNeighbors
from sklearn.preprocessing import OneHotEncoder
APP_TITLE = "Restaurant Recommendation System"

st.set_page_config(page_title=APP_TITLE, layout="wide")
st.markdown('''
<style>
.block-container {padding-top: 1.5rem; padding-bottom: 2rem; max-width: 1180px;}
[data-testid="stMetricValue"] {font-size: 1.65rem;}
.small-note {color: #5f6368; font-size: 0.92rem;}
</style>
''', unsafe_allow_html=True)


df = pd.read_csv("data/restaurants_sample.csv")
st.title(APP_TITLE)
st.caption("Filter by city, cuisine, minimum rating, and review theme to find similar restaurants.")
city = st.sidebar.selectbox("City", sorted(df.city.unique()))
cuisine = st.sidebar.multiselect("Cuisine", sorted(df.cuisine.unique()), default=[sorted(df.cuisine.unique())[0]])
min_rating = st.sidebar.slider("Minimum rating", 3.0, 5.0, 4.0, 0.1)
query = st.sidebar.text_input("Review theme", "fresh lunch")
filtered = df[(df.city == city) & (df.stars >= min_rating)]
if cuisine: filtered = filtered[filtered.cuisine.isin(cuisine)]
encoder = OneHotEncoder(handle_unknown="ignore")
X = encoder.fit_transform(df[["city","cuisine","review_theme"]])
nn = NearestNeighbors(n_neighbors=min(10, len(df))).fit(X)
q = pd.DataFrame([{"city": city, "cuisine": cuisine[0] if cuisine else df.cuisine.iloc[0], "review_theme": query}])
_, idx = nn.kneighbors(encoder.transform(q))
recs = df.iloc[idx[0]]
st.metric("Matching restaurants", len(filtered))
st.plotly_chart(px.bar(filtered.groupby("cuisine", as_index=False).size(), x="cuisine", y="size"), use_container_width=True)
st.subheader("Recommended restaurants")
st.dataframe(recs.sort_values(["stars","review_count"], ascending=False), use_container_width=True, hide_index=True)
st.subheader("Filtered exploration")
st.dataframe(filtered.sort_values("stars", ascending=False), use_container_width=True, hide_index=True)
