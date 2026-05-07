# 🚀 Cloud-Based File Analytics System

A production-ready backend project built with **FastAPI, PostgreSQL, Google Cloud Storage (GCS), BigQuery, and Docker**.

## 🏗️ Architecture

- **FastAPI**: RESTful API for file management and analytics.
- **PostgreSQL**: Metadata storage (filename, size, GCS URL, upload time).
- **GCS**: Scalable object storage for raw files.
- **BigQuery**: Data warehouse for high-performance analytics.
- **Docker**: Containerized environment for consistent deployment.

## ⚙️ Features

- ✅ **File Upload API**: Upload CSV/JSON files.
- ✅ **GCS Integration**: Automatic upload to cloud storage.
- ✅ **Metadata Management**: Stores file info in PostgreSQL.
- ✅ **Data Processing**: Pushes file data to BigQuery for analysis.
- ✅ **Analytics API**: Endpoint to fetch insights from BigQuery.
- ✅ **Swagger Documentation**: Interactive API docs at `/docs`.

## 🛠️ Setup & Installation

### 1. Prerequisites
- Docker & Docker Compose
- Google Cloud Service Account Key (`key.json`)

### 2. Configure Environment
Create a `.env` file (see `.env` template) and fill in your GCP details:
```bash
GCP_PROJECT_ID=your-project-id
GCS_BUCKET_NAME=your-bucket-name
BQ_DATASET_ID=your_dataset_name
```

### 3. Add GCP Credentials
Place your `key.json` (GCP Service Account key) in the root directory.

### 4. Run with Docker
```bash
docker-compose up --build
```

The API will be available at `http://localhost:8000`.

## 🧪 API Endpoints

- `POST /upload`: Upload a file (multipart/form-data).
- `GET /files`: List all uploaded file metadata.
- `GET /analytics`: Fetch data insights from BigQuery.

## 🚀 Interview Pitch
> "I built a distributed file analytics system where users upload data files. I designed REST APIs using FastAPI, stored metadata in PostgreSQL, used GCS for scalable storage, and processed data into BigQuery for analytics. I containerized the entire stack using Docker for easy deployment and scalability."
