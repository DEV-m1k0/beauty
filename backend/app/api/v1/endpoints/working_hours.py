from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.dependencies import require_role
from app.db.session import get_session
from app.models.working_hour import WorkingHour
from app.repositories.working_hour_repo import WorkingHourRepository
from app.schemas.working_hour import WorkingHourCreate, WorkingHourResponse, WorkingHourUpdate

router = APIRouter()


@router.get("/master/{master_id}", response_model=list[WorkingHourResponse])
async def get_by_master(master_id: int, session: AsyncSession = Depends(get_session)):
    return await WorkingHourRepository(session).get_by_master(master_id)


@router.post("", response_model=WorkingHourResponse, dependencies=[Depends(require_role("admin"))])
async def create_working_hour(data: WorkingHourCreate, session: AsyncSession = Depends(get_session)):
    wh = WorkingHour(**data.model_dump())
    return await WorkingHourRepository(session).create(wh)


@router.put("/{wh_id}", response_model=WorkingHourResponse, dependencies=[Depends(require_role("admin"))])
async def update_working_hour(wh_id: int, data: WorkingHourUpdate, session: AsyncSession = Depends(get_session)):
    repo = WorkingHourRepository(session)
    wh = await repo.get_by_id(wh_id)
    if not wh:
        raise HTTPException(status_code=404, detail="Запись расписания не найдена")
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(wh, field, value)
    return await repo.update(wh)


@router.delete("/{wh_id}", dependencies=[Depends(require_role("admin"))])
async def delete_working_hour(wh_id: int, session: AsyncSession = Depends(get_session)):
    repo = WorkingHourRepository(session)
    wh = await repo.get_by_id(wh_id)
    if not wh:
        raise HTTPException(status_code=404, detail="Запись расписания не найдена")
    await repo.delete(wh)
    return {"detail": "Удалено"}
