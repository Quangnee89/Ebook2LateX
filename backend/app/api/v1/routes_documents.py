from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models import Document, FormulaEntry, User
from app.schemas.document import DocumentCreateResponse, DocumentListItem, DocumentSubmitRequest

router = APIRouter(prefix="/documents")


@router.post("/submit", response_model=DocumentCreateResponse)
def submit_document(payload: DocumentSubmitRequest, db: Session = Depends(get_db)):
    user = db.execute(select(User).where(User.username_email == payload.username_email)).scalar_one_or_none()
    if user is None:
        user = User(
            username_email=payload.username_email,
            password_hash="seeded_password_hash",
            full_name=payload.full_name,
            role="Editor",
        )
        db.add(user)
        db.flush()

    document = Document(
        user_id=user.user_id,
        file_name=payload.file_name,
        file_path_url=payload.file_path_url,
        status=payload.status,
    )
    db.add(document)
    db.flush()

    for item in payload.formulas:
        db.add(
            FormulaEntry(
                document_id=document.id,
                order_index=item.order_index,
                latex_content=item.latex_content,
                raw_image_path=item.raw_image_path,
            )
        )

    db.commit()
    return DocumentCreateResponse(
        document_id=str(document.id),
        formula_count=len(payload.formulas),
        status="saved",
    )


@router.get("", response_model=list[DocumentListItem])
def list_documents(db: Session = Depends(get_db)):
    rows = db.execute(select(Document).order_by(Document.upload_date.desc())).scalars().all()
    return [
        DocumentListItem(
            id=str(item.id),
            file_name=item.file_name,
            file_path_url=item.file_path_url,
            status=item.status,
        )
        for item in rows
    ]

