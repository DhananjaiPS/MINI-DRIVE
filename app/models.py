from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime
from app.db import Base

class FileMetadata(Base):
    __tablename__ = "files"
    
    id = Column(Integer, primary_key=True, index=True)
    filename = Column(String)
    gcs_url = Column(String)
    upload_time = Column(DateTime, default=datetime.utcnow)
    size = Column(Integer)  # in bytes
    user_id = Column(String, nullable=True) # For future expansion
