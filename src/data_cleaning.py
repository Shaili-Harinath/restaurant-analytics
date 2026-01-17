#Purpose: raw data → clean

#A. Imports

import pandas as pd


#B. Read raw data

ratings = pd.read_csv("../data/raw_ratings.csv")
place = pd.read_csv("../data/raw_places.csv")


#C. Aggregate ratings

aggregated = (
    ratings
    .groupby("placeID")
    .agg({
        "rating": "mean",
        "food_rating": "mean",
        "service_rating": "mean"
    })
    .reset_index()
)


#D. Merge with places

final_df = aggregated.merge(place, on="placeID", how="inner")


#E. Select columns

final_df = final_df[
    [
        "placeID","name","city","price",
        "other_services","rating",
        "food_rating","service_rating"
    ]
]


#F. Clean price

final_df["price"] = final_df["price"].fillna("unknown")


#G. Clean other services

final_df["has_other_services"] = final_df["other_services"].apply(
    lambda x: "No"
    if pd.isna(x) or str(x).strip().lower() in ["none","no","nan",""]
    else "Yes"
)


#H. Clean city

final_df["city_clean"] = (
    final_df["city"]
    .astype(str)
    .str.strip()
    .str.lower()
    .str.replace(".", "", regex=False)
)

city_mapping = {
    "cd victoria": "ciudad victoria",
    "victoria": "ciudad victoria",
    "slp": "san luis potosi",
    "san luis potos": "san luis potosi",
    "?": None
}

final_df["city_clean"] = final_df["city_clean"].replace(city_mapping)
final_df = final_df.dropna(subset=["city_clean"])

#I. END THIS FILE WITH

def get_clean_data():
    return final_df
