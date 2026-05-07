import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    GCP_PROJECT_ID = os.getenv("GCP_PROJECT_ID")
    GCS_BUCKET_NAME = os.getenv("GCS_BUCKET_NAME")
    BQ_DATASET_ID = os.getenv("BQ_DATASET_ID")
    BQ_TABLE_NAME = os.getenv("BQ_TABLE_NAME")
    DATABASE_URL = os.getenv("DATABASE_URL")

settings = Settings()
