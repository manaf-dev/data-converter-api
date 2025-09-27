import pandas as pd
from fastapi import APIRouter, Depends, Query

from app.services import converters
from app.services.dependencies import (
    parse_csv_input,
    parse_excel_input,
    parse_json_input,
)

router = APIRouter()


@router.post("/api/convert/csv-to-json")
async def csv_to_json(df: pd.DataFrame = Depends(parse_csv_input)):
    return await converters.csv_to_json(df)


@router.post("/api/convert/excel-to-json")
async def excel_to_json(
    df: pd.DataFrame = Depends(parse_excel_input), sheet_name: str = Query(default=None)
):
    return await converters.excel_to_json(df)


@router.post("/api/convert/json-to-csv")
async def json_to_csv(
    df: pd.DataFrame = Depends(parse_json_input),
):
    return await converters.json_to_csv(df)


@router.post("/api/convert/json-to-excel")
async def json_to_excel(
    df: pd.DataFrame = Depends(parse_json_input),
):
    return await converters.json_to_excel(df)
    return await converters.json_to_excel(df)
