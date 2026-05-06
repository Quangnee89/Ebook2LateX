import os
import uuid

from fastapi import APIRouter, File, HTTPException, UploadFile

from app.core.config import settings
from app.schemas.document import ParseFormulaItem, ParsePDFResponse
from app.services import parse_pdf_formulas

router = APIRouter(prefix="/parse")


@router.post("/pdf", response_model=ParsePDFResponse)
async def parse_pdf(file: UploadFile = File(...)):
    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Chi cho phep tap tin PDF.")

    os.makedirs(settings.upload_dir, exist_ok=True)
    safe_name = f"{uuid.uuid4()}-{file.filename}"
    saved_path = os.path.join(settings.upload_dir, safe_name)

    with open(saved_path, "wb") as output:
        output.write(await file.read())

    formulas = parse_pdf_formulas(saved_path)
    return ParsePDFResponse(
        file_name=file.filename,
        formulas=[
            ParseFormulaItem(
                order_index=item.order_index,
                latex_content=item.latex_content,
                raw_image_path=item.raw_image_path,
            )
            for item in formulas
        ],
    )

