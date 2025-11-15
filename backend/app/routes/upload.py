# backend/app/routes/upload.py
from fastapi import APIRouter, Depends, UploadFile, File, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import Upload as UploadModel, User
from app.schemas.upload import UploadResponse
from app.routes.auth import get_current_user
from app.utils.pdf_handler import PDFHandler, OCRHandler
from app.utils.text_processor import clean_text
from app.config import settings
import os
import shutil
from datetime import datetime

router = APIRouter()

@router.post("/", response_model=UploadResponse)
async def upload_file(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Upload and process document"""
    
    # Validate file type
    file_ext = file.filename.split('.')[-1].lower()
    if file_ext not in settings.ALLOWED_EXTENSIONS:
        raise HTTPException(status_code=400, detail="File type not allowed")
    
    # Create unique filename
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{current_user.id}_{timestamp}_{file.filename}"
    file_path = os.path.join(settings.UPLOAD_DIR, filename)
    
    # Save file
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    
    # Extract text based on file type
    extracted_text = ""
    if file_ext == "pdf":
        extracted_text = PDFHandler.extract_text(file_path)
    elif file_ext in ["png", "jpg", "jpeg"]:
        extracted_text = OCRHandler.extract_text_from_image(file_path)
    elif file_ext == "txt":
        with open(file_path, 'r', encoding='utf-8') as f:
            extracted_text = f.read()
    
    extracted_text = clean_text(extracted_text)
    
    # Create database record
    upload_record = UploadModel(
        user_id=current_user.id,
        filename=file.filename,
        file_path=file_path,
        file_type=file_ext,
        extracted_text=extracted_text,
        processed=True
    )
    
    db.add(upload_record)
    db.commit()
    db.refresh(upload_record)
    
    return upload_record

@router.get("/list", response_model=list[UploadResponse])
async def list_uploads(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get all uploads for current user"""
    uploads = db.query(UploadModel).filter(
        UploadModel.user_id == current_user.id
    ).order_by(UploadModel.created_at.desc()).all()
    
    return uploads

@router.get("/{upload_id}", response_model=UploadResponse)
async def get_upload(
    upload_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get specific upload"""
    upload = db.query(UploadModel).filter(
        UploadModel.id == upload_id,
        UploadModel.user_id == current_user.id
    ).first()
    
    if not upload:
        raise HTTPException(status_code=404, detail="Upload not found")
    
    return upload