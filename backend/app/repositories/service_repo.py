from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import joinedload

from app.models.service import Service


class ServiceRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_all(self, category_id: int | None = None, active_only: bool = True) -> list[Service]:
        q = select(Service).options(joinedload(Service.category))
        if active_only:
            q = q.where(Service.is_active.is_(True))
        if category_id:
            q = q.where(Service.category_id == category_id)
        result = await self.session.execute(q.order_by(Service.name))
        return list(result.scalars().all())

    async def get_by_id(self, service_id: int) -> Service | None:
        from app.models.appointment import Appointment
        result = await self.session.execute(
            select(Service)
            .options(joinedload(Service.category), joinedload(Service.appointments))
            .where(Service.id == service_id)
        )
        return result.unique().scalar_one_or_none()

    async def create(self, service: Service) -> Service:
        self.session.add(service)
        await self.session.commit()
        await self.session.refresh(service, ["category"])
        return service

    async def update(self, service: Service) -> Service:
        await self.session.commit()
        await self.session.refresh(service, ["category"])
        return service

    async def delete(self, service: Service) -> None:
        await self.session.delete(service)
        await self.session.commit()
