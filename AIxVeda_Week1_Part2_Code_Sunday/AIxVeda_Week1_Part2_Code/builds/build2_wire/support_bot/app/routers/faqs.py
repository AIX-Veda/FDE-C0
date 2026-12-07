from fastapi import APIRouter, Depends, HTTPException, Query

from app.faqs import search_faqs
from app.services.faq_service import get_faqs

router = APIRouter(prefix="/faqs", tags=["faqs"])


# Order matters: /search must be declared BEFORE /{faq_id}
@router.get("/search")
def search(q: str = Query(min_length=1), limit: int = 5, faqs: list[dict] = Depends(get_faqs)) -> list[dict]:
    return search_faqs(q, faqs, limit)


@router.get("/{faq_id}")
def get_faq(faq_id: int, faqs: list[dict] = Depends(get_faqs)) -> dict:
    for faq in faqs:
        if faq["id"] == faq_id:
            return faq
    raise HTTPException(status_code=404, detail="FAQ not found")
