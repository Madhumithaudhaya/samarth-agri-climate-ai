
import pandas as pd

def clean_crop(df):
    df["production"] = pd.to_numeric(df["production"], errors="coerce")
    df["year"] = df["year"].astype(int)
    return df

def clean_rain(df):
    df["rainfall"] = pd.to_numeric(df["rainfall"], errors="coerce")
    df["year"] = df["year"].astype(int)
    return df
