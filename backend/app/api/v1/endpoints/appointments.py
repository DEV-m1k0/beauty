from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.dependencies import get_current_user, require_role
from app.db.session import get_session
from app.models.user import User
from app.repositories.master_repo import MasterRepository
from app.schemas.appointment import AppointmentCreate, AppointmentResponse, AppointmentStatusUpdate
from app.services.appointment_service import AppointmentService

router = APIRouter()


@router.post("", response_model=AppointmentResponse)
async def create_appointment(
    data: AppointmentCreate,
    user: User = Depends(get_current_user),
    session: AsyncSession = Depends(get_session),
):
    return await AppointmentService(session).create(data, client_id=user.id)


@router.get("/my", response_model=list[AppointmentResponse])
async def my_appointments(
    user: User = Depends(get_current_user),
    session: AsyncSession = Depends(get_session),
):
    return await AppointmentService(session).get_my(client_id=user.id)


@router.get("/master/my", response_model=list[AppointmentResponse])
async def master_appointments(
    user: User = Depends(require_role("master")),
    session: AsyncSession = Depends(get_session),
):
    profile = await MasterRepository(session).get_by_user_id(user.id)
    if not profile:
        return []
    return await AppointmentService(session).get_master_my(master_id=profile.id)


@router.put("/{appt_id}/cancel", response_model=AppointmentResponse)
async def cancel_appointment(
    appt_id: int,
    user: User = Depends(get_current_user),
    session: AsyncSession = Depends(get_session),
):
    return await AppointmentService(session).cancel(appt_id, user_id=user.id)


@router.get("", response_model=list[AppointmentResponse], dependencies=[Depends(require_role("admin"))])
async def all_appointments(session: AsyncSession = Depends(get_session)):
    return await AppointmentService(session).get_all()


@router.put(
    "/{appt_id}/status",
    response_model=AppointmentResponse,
    dependencies=[Depends(require_role("admin", "master"))],
)
async def update_appointment_status(
    appt_id: int,
    data: AppointmentStatusUpdate,
    session: AsyncSession = Depends(get_session),
):
    return await AppointmentService(session).update_status(appt_id, data)
