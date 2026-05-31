from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.working_hour import WorkingHour


class WorkingHourRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_by_master(self, master_id: int) -> list[WorkingHour]:
        result = await self.session.execute(
            select(WorkingHour)
            .where(WorkingHour.master_id == master_id)
            .order_by(WorkingHour.weekday, WorkingHour.start_time)
        )
        return list(result.scalars().all())

    async def get_by_id(self, wh_id: int) -> WorkingHour | None:
        return await self.session.get(WorkingHour, wh_id)

    async def create(self, wh: WorkingHour) -> WorkingHour:
        self.session.add(wh)
        await self.session.commit()
        await self.session.refresh(wh)
        return wh

    async def update(self, wh: WorkingHour) -> WorkingHour:
        await self.session.commit()
        await self.session.refresh(wh)
        return wh

    async def delete(self, wh: WorkingHour) -> None:
        await self.session.delete(wh)
        await self.session.commit()
