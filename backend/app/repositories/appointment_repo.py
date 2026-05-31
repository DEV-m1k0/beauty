import datetime as dt

from sqlalchemy import and_, select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import joinedload

from app.models.appointment import Appointment


class AppointmentRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_all(self) -> list[Appointment]:
        result = await self.session.execute(
            select(Appointment)
            .options(
                joinedload(Appointment.client),
                joinedload(Appointment.master),
                joinedload(Appointment.service),
            )
            .order_by(Appointment.appointment_date.desc(), Appointment.start_time.desc())
        )
        return list(result.scalars().unique().all())

    async def get_by_client(self, client_id: int) -> list[Appointment]:
        result = await self.session.execute(
            select(Appointment)
            .options(
                joinedload(Appointment.master),
                joinedload(Appointment.service),
            )
            .where(Appointment.client_id == client_id)
            .order_by(Appointment.appointment_date.desc(), Appointment.start_time.desc())
        )
        return list(result.scalars().unique().all())

    async def get_by_master(self, master_id: int) -> list[Appointment]:
        result = await self.session.execute(
            select(Appointment)
            .options(
                joinedload(Appointment.client),
                joinedload(Appointment.service),
            )
            .where(Appointment.master_id == master_id)
            .order_by(Appointment.appointment_date.desc(), Appointment.start_time.desc())
        )
        return list(result.scalars().unique().all())

    async def get_by_id(self, appt_id: int) -> Appointment | None:
        result = await self.session.execute(
            select(Appointment)
            .options(
                joinedload(Appointment.client),
                joinedload(Appointment.master),
                joinedload(Appointment.service),
            )
            .where(Appointment.id == appt_id)
        )
        return result.scalar_one_or_none()

    async def has_overlap(
        self, master_id: int, date: dt.date, start: dt.time, end: dt.time, exclude_id: int | None = None,
    ) -> bool:
        q = select(Appointment).where(
            and_(
                Appointment.master_id == master_id,
                Appointment.appointment_date == date,
                Appointment.status.notin_(["cancelled"]),
                Appointment.start_time < end,
                Appointment.end_time > start,
            )
        )
        if exclude_id:
            q = q.where(Appointment.id != exclude_id)
        result = await self.session.execute(q)
        return result.scalar_one_or_none() is not None

    async def create(self, appt: Appointment) -> Appointment:
        self.session.add(appt)
        await self.session.commit()
        await self.session.refresh(appt, ["client", "master", "service"])
        return appt

    async def update(self, appt: Appointment) -> Appointment:
        await self.session.commit()
        await self.session.refresh(appt, ["client", "master", "service"])
        return appt
