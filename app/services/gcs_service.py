from google.cloud import storage
from app.config import settings

def upload_to_gcs(file, filename):
    client = storage.Client(project=settings.GCP_PROJECT_ID)
    bucket = client.bucket(settings.GCS_BUCKET_NAME)

    blob = bucket.blob(filename)
    blob.upload_from_file(file.file)

    return f"https://storage.googleapis.com/{settings.GCS_BUCKET_NAME}/{filename}"
