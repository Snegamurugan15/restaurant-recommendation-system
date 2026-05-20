# Restaurant Data Notes

The original folder at `E:\Snega Files Asus original\BDA term 1\Projects Term 1\Nikhil Shah` contains the full Yelp business JSON and processed review tables. Those files are large:

- `yelp_academic_dataset_business.json` - about 146 MB, above GitHub's normal single-file limit.
- `df_yelp_review.csv` - about 68 MB.
- `aggregated_reviews.csv` - about 38 MB.
- `df_yelp_business.csv` - about 15 MB.

For a clean public portfolio repository, this repo includes:

- `result_df.csv` - original processed category-feature matrix used by the KNN workflow.
- `samples/df_yelp_business_sample.csv` - sample of the processed business table.
- `samples/df_yelp_review_sample.csv` - sample of the review table.
- `samples/aggregated_reviews_sample.csv` - sample of aggregated review text.
- `samples/yelp_academic_dataset_business_sample.jsonl` - sample of the raw Yelp business JSONL file.

Use the original local folder or the official Yelp dataset source to regenerate the full processed tables.
