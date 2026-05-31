from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import joinedload

from app.models.master_profile import MasterProfile


class MasterRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_all(self) -> list[MasterProfile]:
        result = await self.session.execute(
            select(MasterProfile).options(joinedload(MasterProfile.user)).order_by(MasterProfile.id)
        )
        return list(result.scalars().all())

    async def get_by_id(self, master_id: int) -> MasterProfile | None:
        result = await self.session.execute(
            select(MasterProfile).options(joinedload(MasterProfile.user)).where(MasterProfile.id == master_id)
        )
        return result.scalar_one_or_none()

    async def get_by_user_id(self, user_id: int) -> MasterProfile | None:
        result = await self.session.execute(
            select(MasterProfile).options(joinedload(MasterProfile.user)).where(MasterProfile.user_id == user_id)
        )
        return result.scalar_one_or_none()

    async def create(self, profile: MasterProfile) -> MasterProfile:
        self.session.add(profile)
        await self.session.commit()
        await self.session.refresh(profile, ["user"])
        return profile

    async def update(self, profile: MasterProfile) -> MasterProfile:
        await self.session.commit()
        await self.session.refresh(profile, ["user"])
        return profile
