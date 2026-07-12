from fastapi import APIRouter, UploadFile, File
from app.services.upload_service import UploadService

router = APIRouter()


@router.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    job = UploadService.upload(file)

    return {
        "filename": file.filename,
        **job
    }