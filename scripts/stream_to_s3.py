import requests
import boto3
import json
import time
from datetime import datetime, UTC

# S3 bucket
BUCKET_NAME = "aqi-data-dhwanit-project"

# create S3 client
s3 = boto3.client("s3")

# AQI API
url = "https://api.waqi.info/feed/delhi/?token=demo"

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

        file_name = f"raw/aqi-stream/aqi_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"

        json_data = json.dumps(record)

        s3.put_object(
            Bucket=BUCKET_NAME,
            Key=file_name,
            Body=json_data
        )

        print("Uploaded:", file_name)

    except Exception as e:
        print("Error:", e)

    time.sleep(30)