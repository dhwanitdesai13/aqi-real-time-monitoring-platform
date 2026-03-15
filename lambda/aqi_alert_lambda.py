import json
import boto3

sns = boto3.client('sns')

TOPIC_ARN = "arn:aws:sns:ap-south-1:679846927794:my_topic"

THRESHOLD = 200

def lambda_handler(event, context):

    for record in event['Records']:

        body = json.loads(record['body'])

        aqi = body.get("aqi")
        city = body.get("city")

        if aqi and aqi > THRESHOLD:

            message = f"⚠️ High AQI Alert!\nCity: {city}\nAQI Level: {aqi}"

            sns.publish(
                TopicArn=TOPIC_ARN,
                Message=message,
                Subject="Air Quality Alert"
            )

    return {"status": "processed"}