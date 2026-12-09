from pathlib import Path
from typing import Annotated
from fastapi import APIRouter, File, UploadFile, Form, HTTPException
from services.data_parsing_service import parse_excel_file
from services.data_send_service import send_data_to_api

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
async def upload_file(, file: UploadFile = File(...)):
    """
    Endpoint to handle file uploads.
    """
    try:
        file_path = Path("uploads") / Path(file.filename).name

        contents = await file.read()

        with open(file_path, "wb") as f:
            f.write(contents)

        df = await parse_excel_file(str(file_path))
        await send_data_to_api(df.to_dict("records"), "") 
        """TODO: Implement settings to get the API URL from configuration or environment variables."""
        return {
            "message": f"Successfully processed {file.filename}",
            "rows": len(df)
        }

    except Exception as ex:
        raise HTTPException(
            status_code=500,
            detail=str(ex)
        )

    finally:
        await file.close()