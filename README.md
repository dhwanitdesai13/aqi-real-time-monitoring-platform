# Real-Time Air Quality Index (AQI) Tracking & Analytics Platform

## Project Overview

This project implements an **end-to-end real-time data engineering pipeline** that collects, processes, analyzes, and visualizes Air Quality Index (AQI) data using AWS cloud services.

The system ingests real-time AQI data using Python, stores it in an Amazon S3 data lake, catalogs the data using AWS Glue, performs analytics with Amazon Athena, and visualizes trends through Grafana dashboards. Additionally, an automated alerting system using AWS Lambda and Amazon SNS sends email notifications when AQI levels exceed predefined thresholds.

This project demonstrates **real-time data ingestion, serverless data processing, cloud data lakes, analytics, and monitoring**, which are key components of modern data engineering systems.

---

## Architecture

The platform follows a cloud-native architecture using AWS services.

**Data Flow**

External AQI API → Python Producer → Amazon S3 Data Lake → AWS Glue Catalog → Amazon Athena → Grafana Dashboard
↓
AWS Lambda → SNS Alerts

### Architecture Components

1. **Data Ingestion**

   * Python application fetches AQI data from an external API.
   * Data is streamed and uploaded to Amazon S3.

2. **Data Lake Storage**

   * Amazon S3 stores raw AQI data.
   * Structured folder layers:

     * Raw
     * Processed
     * Analytical

3. **Data Catalog**

   * AWS Glue Crawler scans S3 data.
   * Creates schema tables in AWS Glue Data Catalog.

4. **Query Engine**

   * Amazon Athena performs SQL queries on S3 data.

5. **Real-Time Monitoring**

   * AWS Lambda analyzes AQI values.
   * Triggers alerts when AQI exceeds threshold.

6. **Notification System**

   * Amazon SNS sends email notifications for high AQI events.

7. **Visualization**

   * Grafana dashboards visualize AQI trends and analytics.

---

## Technology Stack

* **Programming Language**

  * Python

* **Cloud Platform**

  * AWS

* **AWS Services Used**

  * Amazon S3
  * AWS Glue
  * Amazon Athena
  * AWS Lambda
  * Amazon SNS
  * Amazon CloudWatch

* **Visualization**

  * Grafana

* **Libraries**

  * boto3
  * requests
  * pandas

---

## Project Structure

```
aqi-monitoring-platform
│
├── scripts
│   ├── fetch_aqi_data.py
│   └── stream_to_s3.py
│
├── lambda
│   └── aqi_alert_lambda.py
│
├── dashboard
│   └── grafana_panels.json
│
├── architecture
│   └── architecture_diagram.png
│
├── requirements.txt
└── README.md
```

---

## Features

* Real-time AQI data ingestion
* Cloud-native data lake architecture
* Serverless SQL analytics
* Automated pollution alerts
* Interactive monitoring dashboards

---

## Setup Instructions

### 1. Clone the Repository

```
git clone https://github.com/yourusername/aqi-real-time-monitoring-platform.git
cd aqi-real-time-monitoring-platform
```

### 2. Install Dependencies

```
pip install -r requirements.txt
```

### 3. Configure AWS Credentials

```
aws configure
```

Provide:

* AWS Access Key
* AWS Secret Key
* Region (example: ap-south-1)

### 4. Start Data Ingestion

```
python scripts/stream_to_s3.py
```

This will continuously fetch AQI data and upload it to Amazon S3.

---

## Example SQL Query (Athena)

```
SELECT 
    from_iso8601_timestamp(timestamp) AS time,
    aqi
FROM aqi_stream
ORDER BY time;
```

---

## Dashboard Metrics

The Grafana dashboard visualizes:

* AQI trend over time
* Average AQI
* Current AQI level
* Pollution spikes

---

## Alert System

Lambda continuously checks AQI levels.

If AQI exceeds the threshold:

```
AQI > 200
```

SNS automatically sends an email alert.

Example notification:

```
High AQI Alert
City: Delhi
AQI Level: 320
```

---

## Learning Outcomes

This project demonstrates practical experience with:

* Real-time data pipelines
* Cloud data lakes
* Serverless analytics
* Event-driven alerting systems
* Data visualization platforms

---

## Future Improvements

* Integrate streaming services such as Apache Kafka or AWS Kinesis
* Add historical AQI prediction using machine learning
* Build a web interface for live monitoring
* Add multi-city AQI comparison dashboards

---

## Author

Dhwanit Desai
