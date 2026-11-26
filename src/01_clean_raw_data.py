import pandas as pd
from datetime import date

path = "../data/raw/gpx-tracks-from-hikr.org.csv"
df = pd.read_csv(path)

# Capture necessary columns
FEATURES = [
    "start_time",
    "end_time",
    "uphill",
    "length_3d"
]
df = df[FEATURES]

# Clean data
df["end_time"] = pd.to_datetime(df["end_time"], errors="coerce")
df["start_time"] = pd.to_datetime(df["start_time"], errors="coerce")
df = df.dropna()

df["elapsed_time(hours)"] = (df["end_time"] - df["start_time"]).dt.total_seconds() / 3600
df = df.drop(columns=["end_time", "start_time"])

df = df.rename(columns={"uphill": "elevation_gain(feet)"})
df["elevation_gain(feet)"] = df["elevation_gain(feet)"] * 3.28084

df = df.rename(columns={"length_3d": "distance(miles)"})
df["distance(miles)"] = df["distance(miles)"] * 3.28084 / 5280

# Get reasonable data
df = df[
    (df["elapsed_time(hours)"] >= 0.5) & (df["elapsed_time(hours)"] <= 16) &
    (df["elevation_gain(feet)"] >= 0) & (df["elevation_gain(feet)"] <= 10000) &
    (df["distance(miles)"] >= 0.5) & (df["distance(miles)"] <= 20)
]

df.to_csv("../data/processed/cleaned_hike_data.csv")

