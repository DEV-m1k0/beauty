from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import joinedload

from app.models.review import Review


class ReviewRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_all(self) -> list[Review]:
        result = await self.session.execute(
            select(Review)
            .options(joinedload(Review.client), joinedload(Review.master))
            .order_by(Review.created_at.desc())
        )
        return list(result.scalars().unique().all())

    async def get_by_master(self, master_id: int) -> list[Review]:
        result = await self.session.execute(
            select(Review)
            .options(joinedload(Review.client), joinedload(Review.master))
            .where(Review.master_id == master_id)
            .order_by(Review.created_at.desc())
        )
        return list(result.scalars().unique().all())

    async def get_by_id(self, review_id: int) -> Review | None:
        return await self.session.get(Review, review_id)

    async def create(self, review: Review) -> Review:
        self.session.add(review)
        await self.session.commit()
        await self.session.refresh(review, ["client", "master"])
        return review

    async def delete(self, review: Review) -> None:
        await self.session.delete(review)
        await self.session.commit()
