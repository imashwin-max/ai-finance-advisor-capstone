import logging

from fastapi import APIRouter, Depends, File, HTTPException, UploadFile, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.deps import get_current_user
from app.models import User
from app.services.weekly_review import build_weekly_summary, generate_review

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/review", tags=["weekly-review"])


@router.post("/weekly")
async def create_weekly_review(
    file: UploadFile = File(...),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    del db  # This MVP reads the uploaded file only; it does not persist transactions.

    if not file.filename or not file.filename.lower().endswith(".csv"):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Upload a CSV file.",
        )

    content = await file.read()
    try:
        csv_text = content.decode("utf-8-sig")
    except UnicodeDecodeError as error:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="CSV must use UTF-8 encoding.",
        ) from error

    try:
        summary = build_weekly_summary(csv_text)
    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(error),
        ) from error

    try:
        review = generate_review(summary)
    except Exception:
        logger.exception("Weekly review generation failed for user %s", current_user.id)
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail="The review service is unavailable. Please try again.",
        )

    return {
        "summary": summary,
        "review": review,
        "data_note": (
            "This review uses expense transactions recorded in the uploaded CSV only. "
            "The file is analysed for this request and is not saved in this MVP."
        ),
    }
