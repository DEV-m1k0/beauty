from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.dependencies import require_role
from app.core.security import hash_password
from app.db.session import get_session
from app.models.master_profile import MasterProfile
from app.models.role import Role
from app.models.user import User
from app.repositories.master_repo import MasterRepository
from app.repositories.working_hour_repo import WorkingHourRepository
from app.schemas.master import MasterCreate, MasterResponse, MasterUpdate
from app.schemas.working_hour import WorkingHourResponse

router = APIRouter()


def _master_response(m: MasterProfile) -> MasterResponse:
    return MasterResponse(
        id=m.id,
        user_id=m.user_id,
        full_name=m.user.full_name,
        email=m.user.email,
        phone=m.user.phone,
        specialization=m.specialization,
        experience_years=m.experience_years,
        bio=m.bio,
        photo_url=m.photo_url,
    )


@router.get("", response_model=list[MasterResponse])
async def list_masters(session: AsyncSession = Depends(get_session)):
    masters = await MasterRepository(session).get_all()
    return [_master_response(m) for m in masters]


@router.get("/{master_id}", response_model=MasterResponse)
async def get_master(master_id: int, session: AsyncSession = Depends(get_session)):
    m = await MasterRepository(session).get_by_id(master_id)
    if not m:
        raise HTTPException(status_code=404, detail="Мастер не найден")
    return _master_response(m)


@router.get("/{master_id}/schedule", response_model=list[WorkingHourResponse])
async def get_master_schedule(master_id: int, session: AsyncSession = Depends(get_session)):
    return await WorkingHourRepository(session).get_by_master(master_id)


@router.post("", response_model=MasterResponse, dependencies=[Depends(require_role("admin"))])
async def create_master(data: MasterCreate, session: AsyncSession = Depends(get_session)):
    role = await session.scalar(select(Role).where(Role.name == "master"))
    if not role:
        raise HTTPException(status_code=500, detail="Роль master не найдена")

    existing = await session.scalar(select(User).where(User.email == data.email))
    if existing:
        raise HTTPException(status_code=400, detail="Email уже зарегистрирован")

    user = User(
        full_name=data.full_name,
        email=data.email,
        phone=data.phone,
        hashed_password=hash_password(data.password),
        role_id=role.id,
    )
    session.add(user)
    await session.flush()

    profile = MasterProfile(
        user_id=user.id,
        specialization=data.specialization,
        experience_years=data.experience_years,
        bio=data.bio,
        photo_url=data.photo_url,
    )
    repo = MasterRepository(session)
    profile = await repo.create(profile)
    return _master_response(profile)


@router.put("/{master_id}", response_model=MasterResponse, dependencies=[Depends(require_role("admin"))])
async def update_master(master_id: int, data: MasterUpdate, session: AsyncSession = Depends(get_session)):
    repo = MasterRepository(session)
    m = await repo.get_by_id(master_id)
    if not m:
        raise HTTPException(status_code=404, detail="Мастер не найден")
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(m, field, value)
    m = await repo.update(m)
    return _master_response(m)
