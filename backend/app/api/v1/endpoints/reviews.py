from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.dependencies import get_current_user, require_role
from app.db.session import get_session
from app.models.review import Review
from app.models.user import User
from app.repositories.review_repo import ReviewRepository
from app.schemas.review import ReviewCreate, ReviewResponse

router = APIRouter()


def _review_response(r: Review) -> ReviewResponse:
    return ReviewResponse(
        id=r.id,
        client_id=r.client_id,
        client_name=r.client.full_name if r.client else None,
        master_id=r.master_id,
        master_name=r.master.user.full_name if r.master and r.master.user else None,
        rating=r.rating,
        text=r.text,
        created_at=r.created_at,
    )


@router.get("", response_model=list[ReviewResponse])
async def list_reviews(session: AsyncSession = Depends(get_session)):
    reviews = await ReviewRepository(session).get_all()
    return [_review_response(r) for r in reviews]


@router.post("", response_model=ReviewResponse)
async def create_review(
    data: ReviewCreate,
    user: User = Depends(get_current_user),
    session: AsyncSession = Depends(get_session),
):
    review = Review(
        client_id=user.id,
        master_id=data.master_id,
        rating=data.rating,
        text=data.text,
    )
    review = await ReviewRepository(session).create(review)
    return _review_response(review)


@router.delete("/{review_id}", dependencies=[Depends(require_role("admin"))])
async def delete_review(review_id: int, session: AsyncSession = Depends(get_session)):
    repo = ReviewRepository(session)
    review = await repo.get_by_id(review_id)
    if not review:
        raise HTTPException(status_code=404, detail="Отзыв не найден")
    await repo.delete(review)
    return {"detail": "Удалено"}
