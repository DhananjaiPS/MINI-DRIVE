import os
import shutil
from fastapi import APIRouter, UploadFile, File, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db import get_db
from app.models import FileMetadata
from app.services.gcs_service import upload_to_gcs
from app.services.bq_service import upload_to_bigquery, get_analytics

router = APIRouter()

@router.post("/upload")
async def upload_file(file: UploadFile = File(...), db: Session = Depends(get_db)):
    try:
        # 1. Upload to GCS
        gcs_url = upload_to_gcs(file, file.filename)
        
        # 2. Save Metadata to PostgreSQL
        file_metadata = FileMetadata(
            filename=file.filename,
            gcs_url=gcs_url,
            size=file.size if hasattr(file, 'size') else 0
        )
        db.add(file_metadata)
        db.commit()
        db.refresh(file_metadata)
        
        # 3. Save locally temporarily for processing
        temp_dir = "temp_uploads"
        os.makedirs(temp_dir, exist_ok=True)
        file_path = os.path.join(temp_dir, file.filename)
        
        # We need to read the file again since gcs_service might have consumed it
        # Actually, in gcs_service we used file.file, so we might need to seek(0)
        file.file.seek(0)
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        
        # 4. Push to BigQuery
        bq_status = upload_to_bigquery(file_path)
        
        # 5. Clean up temp file
        if os.path.exists(file_path):
            os.remove(file_path)
        
        return {
            "message": "File processed successfully",
            "id": file_metadata.id,
            "filename": file_metadata.filename,
            "gcs_url": gcs_url,
            "bq_ingestion": bq_status
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/files")
def list_files(db: Session = Depends(get_db)):
    return db.query(FileMetadata).all()

@router.get("/files/{file_id}/download")
def download_file(file_id: int, db: Session = Depends(get_db)):
    file_record = db.query(FileMetadata).filter(FileMetadata.id == file_id).first()
    if not file_record:
        raise HTTPException(status_code=404, detail="File not found")
    
    from google.cloud import storage
    from app.config import settings
    from datetime import timedelta
    from fastapi.responses import RedirectResponse
    
    try:
        client = storage.Client(project=settings.GCP_PROJECT_ID)
        bucket = client.bucket(settings.GCS_BUCKET_NAME)
        blob = bucket.blob(file_record.filename)
        
        # Generate a signed URL valid for 1 hour
        signed_url = blob.generate_signed_url(
            version="v4",
            expiration=timedelta(hours=1),
            method="GET"
        )
        return RedirectResponse(signed_url)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to generate download link: {e}")

@router.get("/analytics")
def analytics():
    return get_analytics()
