import pandas as pd
import io
from fastapi.responses import StreamingResponse


async def csv_to_json(df: pd.DataFrame):

    metadata = {
        "rows": len(df),
        "columns": list(df.columns),
    }

    return {"metadata": metadata, "data": df.to_dict(orient="records")}


async def excel_to_json(df: pd.DataFrame):

    metadata = {
        "rows": len(df),
        "columns": list(df.columns),
    }

    return {"metadata": metadata, "data": df.to_dict(orient="records")}


async def json_to_csv(df: pd.DataFrame):

    output = io.StringIO()
    df.to_csv(output, index=False)
    output.seek(0)

    return StreamingResponse(
        iter([output.getvalue()]),
        media_type="text/csv",
    )


async def json_to_excel(df: pd.DataFrame):
    output = io.BytesIO()
    with pd.ExcelWriter(output, engine="openpyxl") as writer:
        df.to_excel(writer, index=False, sheet_name="Sheet1")
    output.seek(0)

    return StreamingResponse(
        output,
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    )
