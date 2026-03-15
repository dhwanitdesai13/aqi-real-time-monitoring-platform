import requests
import pandas as pd
from datetime import datetime
import os

# WAQI demo API
url = "https://api.waqi.info/feed/delhi/?token=demo"

response = requests.get(url)
data = response.json()

# extract useful fields
record = {
    "city": data["data"]["city"]["name"],
    "aqi": data["data"]["aqi"],
    "pm25": data["data"]["iaqi"].get("pm25", {}).get("v"),
    "pm10": data["data"]["iaqi"].get("pm10", {}).get("v"),
    "temperature": data["data"]["iaqi"].get("t", {}).get("v"),
    "timestamp": datetime.utcnow().isoformat()
}

df = pd.DataFrame([record])

print(df)

# create data folder
os.makedirs("data", exist_ok=True)

filename = f"data/aqi_data_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"

df.to_json(filename, orient="records")

print(f"\nData saved to {filename}")