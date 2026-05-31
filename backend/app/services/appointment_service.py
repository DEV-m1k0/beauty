import datetime as dt

from fastapi import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.appointment import Appointment
from app.repositories.appointment_repo import AppointmentRepository
from app.repositories.master_repo import MasterRepository
from app.repositories.service_repo import ServiceRepository
from app.repositories.working_hour_repo import WorkingHourRepository
from app.schemas.appointment import AppointmentCreate, AppointmentResponse, AppointmentStatusUpdate


VALID_STATUSES = {"approved", "cancelled", "completed"}


def _appt_response(a: Appointment) -> AppointmentResponse:
    return AppointmentResponse(
        id=a.id,
        client_id=a.client_id,
        client_name=a.client.full_name if a.client else None,
        master_id=a.master_id,
        master_name=a.master.user.full_name if a.master and a.master.user else None,
        service_id=a.service_id,
        service_name=a.service.name if a.service else None,
        appointment_date=a.appointment_date,
        start_time=a.start_time,
        end_time=a.end_time,
        status=a.status,
        comment=a.comment,
        created_at=a.created_at,
    )


class AppointmentService:
    def __init__(self, session: AsyncSession):
        self.repo = AppointmentRepository(session)
        self.master_repo = MasterRepository(session)
        self.service_repo = ServiceRepository(session)
        self.wh_repo = WorkingHourRepository(session)

    async def create(self, data: AppointmentCreate, client_id: int) -> AppointmentResponse:
        service = await self.service_repo.get_by_id(data.service_id)
        if not service or not service.is_active:
            raise HTTPException(status_code=400, detail="Услуга не найдена или неактивна")

        master = await self.master_repo.get_by_id(data.master_id)
        if not master:
            raise HTTPException(status_code=400, detail="Мастер не найден")

        start_dt = dt.datetime.combine(data.appointment_date, data.start_time)
        end_dt = start_dt + dt.timedelta(minutes=service.duration_minutes)
        end_time = end_dt.time()

        weekday = data.appointment_date.weekday()
        working_hours = await self.wh_repo.get_by_master(data.master_id)
        wh_match = [
            wh for wh in working_hours
            if wh.weekday == weekday and not wh.is_day_off
        ]
        if not wh_match:
            raise HTTPException(status_code=400, detail="Мастер не работает в этот день")

        in_schedule = any(
            wh.start_time <= data.start_time and end_time <= wh.end_time
            for wh in wh_match
        )
        if not in_schedule:
            raise HTTPException(status_code=400, detail="Время вне рабочего графика мастера")

        has_overlap = await self.repo.has_overlap(
            master_id=data.master_id,
            date=data.appointment_date,
            start=data.start_time,
            end=end_time,
        )
        if has_overlap:
            raise HTTPException(status_code=400, detail="Это время уже занято у мастера")

        appt = Appointment(
            client_id=client_id,
            master_id=data.master_id,
            service_id=data.service_id,
            appointment_date=data.appointment_date,
            start_time=data.start_time,
            end_time=end_time,
            status="created",
            comment=data.comment,
        )
        appt = await self.repo.create(appt)
        return _appt_response(appt)

    async def get_my(self, client_id: int) -> list[AppointmentResponse]:
        appts = await self.repo.get_by_client(client_id)
        return [_appt_response(a) for a in appts]

    async def get_master_my(self, master_id: int) -> list[AppointmentResponse]:
        appts = await self.repo.get_by_master(master_id)
        return [_appt_response(a) for a in appts]

    async def get_all(self) -> list[AppointmentResponse]:
        appts = await self.repo.get_all()
        return [_appt_response(a) for a in appts]

    async def cancel(self, appt_id: int, user_id: int) -> AppointmentResponse:
        appt = await self.repo.get_by_id(appt_id)
        if not appt:
            raise HTTPException(status_code=404, detail="Запись не найдена")
        if appt.client_id != user_id:
            raise HTTPException(status_code=403, detail="Нет прав для отмены этой записи")
        if appt.status == "cancelled":
            raise HTTPException(status_code=400, detail="Запись уже отменена")
        appt.status = "cancelled"
        appt = await self.repo.update(appt)
        return _appt_response(appt)

    async def update_status(self, appt_id: int, data: AppointmentStatusUpdate) -> AppointmentResponse:
        if data.status not in VALID_STATUSES:
            raise HTTPException(status_code=400, detail=f"Недопустимый статус: {data.status}")
        appt = await self.repo.get_by_id(appt_id)
        if not appt:
            raise HTTPException(status_code=404, detail="Запись не найдена")
        appt.status = data.status
        appt = await self.repo.update(appt)
        return _appt_response(appt)
