import requests
import pandas as pd
import time
import os
from datetime import datetime, UTC

# API endpoint
url = "https://api.waqi.info/feed/delhi/?token=demo"

# ensure data folder exists
os.makedirs("data", exist_ok=True)

while True:
    
    try:
        response = requests.get(url)
        data = response.json()

        record = {
            "city": data["data"]["city"]["name"],
            "aqi": data["data"]["aqi"],
            "pm25": data["data"]["iaqi"].get("pm25", {}).get("v"),
            "pm10": data["data"]["iaqi"].get("pm10", {}).get("v"),
            "temperature": data["data"]["iaqi"].get("t", {}).get("v"),
            "timestamp": datetime.now(UTC).isoformat()
        }

        df = pd.DataFrame([record])

        print(df)

        filename = f"data/aqi_stream_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"

        df.to_json(filename, orient="records")

        print(f"Saved: {filename}\n")

    except Exception as e:
        print("Error:", e)

    # wait before next fetch
    time.sleep(30)