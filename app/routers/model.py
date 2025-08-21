from fastapi import APIRouter, File, UploadFile
import os
import shutil
from app.services import files,pdf

router = APIRouter(prefix="/api/model")


@router.post("/train")
def train_model(file: UploadFile = File(...)):
    data = files.upload_file(file)
    text = pdf.extract_text(data['path'])
    
    return [{"message": "Text extracted succesfully", "data": text}]
