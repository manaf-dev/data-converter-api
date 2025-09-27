import io

import pandas as pd
from fastapi import File, HTTPException, UploadFile

from app.core.exceptions import FileTooLargeException

MAX_FILE_SIZE = 5 * 1024 * 1024  # 5 MB


async def _check_file_size(file: UploadFile):
    content = await file.read()
    size = len(content)
    if size > MAX_FILE_SIZE:
        raise FileTooLargeException(size=size, limit=MAX_FILE_SIZE)
    await file.seek(0)  # Reset file pointer after reading
    return content


async def parse_json_input(
    file: UploadFile = File(...),
):

    if file.content_type not in ["application/json"]:
        raise HTTPException(status_code=400, detail="Invalid file type. Expected JSON.")

    content = await _check_file_size(file)
    try:
        df = pd.read_json(io.BytesIO(content), lines=True)
    except ValueError:
        df = pd.read_json(io.BytesIO(content), lines=False)
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail={
                "error": "Parsing failed",
                "message": str(e),
                "filename": file.filename,
            },
        )

    return df


async def parse_csv_input(file: UploadFile = File(...)):
    if file.content_type not in ["text/csv", "application/vnd.ms-excel"]:
        raise HTTPException(status_code=400, detail="Invalid file type. Expected CSV.")

    content = await _check_file_size(file)
    try:
        df = pd.read_csv(io.BytesIO(content))
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail={
                "error": "Parsing failed",
                "message": str(e),
                "filename": file.filename,
            },
        )

    return df


async def parse_excel_input(file: UploadFile = File(...), sheet_name: str = None):
    if file.content_type not in [
        "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        "application/vnd.ms-excel",
    ]:
        raise HTTPException(
            status_code=400, detail="Invalid file type. Expected Excel."
        )

    content = await _check_file_size(file)
    try:
        df = pd.read_excel(io.BytesIO(content), sheet_name=sheet_name)
        if isinstance(df, dict):  # Multiple sheets
            first_key = next(iter(df))
            df = df[first_key]
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail={
                "error": "Parsing failed",
                "message": str(e),
                "filename": file.filename,
            },
        )

    return df
    return df
