#Purpose: answer questions using clean data

#A. Imports

import pandas as pd
from data_cleaning import get_clean_data


#B. Load clean data

final_df = get_clean_data()


#C. Services vs rating

service_analysis = (
    final_df
    .groupby("has_other_services")["rating"]
    .mean()
    .reset_index()
)


#D. Price vs rating

price_analysis = (
    final_df
    .groupby("price")["rating"]
    .mean()
    .reset_index()
)


#E. City vs rating

city_analysis = (
    final_df
    .groupby("city_clean")["rating"]
    .mean()
    .reset_index()
    .sort_values(by="rating", ascending=False)
)


#F. END THIS FILE WITH

def get_analysis_results():
    return service_analysis, price_analysis, city_analysis
