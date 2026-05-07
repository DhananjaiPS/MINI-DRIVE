# 🚀 Cloud-Based File Analytics System

A production-ready full-stack application built with **FastAPI, PostgreSQL, Google Cloud Storage (GCS), BigQuery, and Docker**. This project features a modern, glassmorphism UI for seamless file uploads and multidimensional data analytics.

## 🏗️ Architecture

- **Frontend Dashboard**: Vanilla JS, HTML, and CSS featuring dark-mode, glassmorphism, and micro-animations.
- **FastAPI Backend**: Asynchronous RESTful API handling file streams and cloud integrations.
- **PostgreSQL**: Stores metadata (filename, size, GCS URL, upload timestamp).
- **Google Cloud Storage**: Securely stores the raw uploaded files.
- **BigQuery**: High-performance data warehouse handling OLAP-style analytics. Uses `WRITE_TRUNCATE` and dynamic schema auto-detection for seamless multi-format CSV/JSON ingestion.
- **Docker**: Fully containerized environment for consistent deployment.

## ⚙️ Key Features

- ✅ **Professional UI**: Drag-and-drop file upload zone and dynamic data tables for instant analytics.
- ✅ **Dynamic BigQuery Ingestion**: Automatically creates datasets and updates table schemas based on the uploaded file (`autodetect=True`).
- ✅ **Secure Downloads**: Generates 1-hour expiring **Signed URLs** for secure file downloads from private GCS buckets.
- ✅ **Multidimensional Testing**: Includes a Python script (`generate_retail_data.py`) to generate realistic 1500+ row IoT/Smart Retail datasets for testing OLAP queries.
- ✅ **Interactive Documentation**: Swagger API docs available at `/docs`.

## 🛠️ Setup & Installation

### 1. Prerequisites
- Docker & Docker Compose
- Google Cloud Service Account Key (`key.json`)
- Python 3.9+ (optional, for running local scripts)

### 2. Configure Environment
Create a `.env` file in the root directory and fill in your GCP details:
```bash
GCP_PROJECT_ID=your-project-id
GCS_BUCKET_NAME=your-bucket-name
BQ_DATASET_ID=your_dataset_name
BQ_TABLE_NAME=file_data
DATABASE_URL=postgresql://user:password@db:5432/mydb
```

### 3. Add GCP Credentials
Place your `key.json` (GCP Service Account key) in the root directory.

### 4. Run with Docker
Start the entire stack with a single command:
```bash
docker-compose up --build
```
The Dashboard and API will be instantly available at `http://localhost:8000`.

## 🧪 Included Datasets

To test the BigQuery analytics, we have included fun datasets and generators:
- `generate_retail_data.py`: Run this script to generate `smart_retail_bigquery_dataset.csv` (1500 rows of multidimensional retail data).
- `crazy_space_data.csv`: Sci-fi spaceship telemetry data.
- `crazy_time_travel.json`: Time travel paradox analytics.

## 🌐 API Endpoints

- `GET /` : Renders the Analytics Dashboard UI.
- `POST /api/upload`: Upload a file to GCS and ingest into BigQuery.
- `GET /api/files`: List all uploaded file metadata from PostgreSQL.
- `GET /api/files/{id}/download`: Securely redirects to a GCS Signed URL.
- `GET /api/analytics`: Fetches real-time insights and sample rows from BigQuery.


> *"I built a distributed, containerized file analytics system. The frontend streams data to a FastAPI backend, which pushes the raw file to a private Google Cloud Storage bucket and saves the state in PostgreSQL. A background ETL process then ingests the data into BigQuery with dynamic schema detection. I also implemented Signed URLs to ensure secure, expiring access to the cloud storage resources."*
