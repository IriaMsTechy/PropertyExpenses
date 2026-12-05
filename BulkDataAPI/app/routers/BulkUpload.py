from typing import Annotated
from fastapi import APIRouter, File, UploadFile, Form, HTTPException

router = APIRouter(
    prefix="/bulk-upload",
    tags=["Json_Bulk_Upload"],
)

@router.get("/api/get-all")
async def get_bulk_download():
    """
    Endpoint to provide information about bulk data download.
    """
    return []

@router.post("/api/upload")
async def upload_bulk_data():
    """
    Endpoint to handle bulk data upload.
    """
    # Logic for handling bulk data upload goes here
    return []

@router.post("/api/uploadFile")
async def upload_file(file: UploadFile = File(...)):
    """
    Endpoint to handle file uploads.
    """
    try:
        contents = file.file.read()
        with open(file.filename, 'wb') as f:
            f.write(contents)
    except Exception:
        raise HTTPException(status_code=500, detail='Something went wrong')
    finally:
        file.file.close()

    return {"message": f"Successfully uploaded {file.filename}"}