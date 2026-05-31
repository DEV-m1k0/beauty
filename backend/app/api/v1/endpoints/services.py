from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.dependencies import require_role
from app.db.session import get_session
from app.models.service import Service
from app.repositories.service_repo import ServiceRepository
from app.schemas.service import ServiceCreate, ServiceResponse, ServiceUpdate

router = APIRouter()


def _response(s: Service) -> ServiceResponse:
    return ServiceResponse(
        id=s.id, name=s.name, description=s.description, price=float(s.price),
        duration_minutes=s.duration_minutes, category_id=s.category_id,
        category_name=s.category.name if s.category else None,
        image_url=s.image_url, is_active=s.is_active,
    )


@router.get("", response_model=list[ServiceResponse])
async def list_services(
    category_id: int | None = Query(None),
    session: AsyncSession = Depends(get_session),
):
    services = await ServiceRepository(session).get_all(category_id=category_id)
    return [_response(s) for s in services]


@router.get("/{service_id}", response_model=ServiceResponse)
async def get_service(service_id: int, session: AsyncSession = Depends(get_session)):
    s = await ServiceRepository(session).get_by_id(service_id)
    if not s:
        raise HTTPException(status_code=404, detail="Услуга не найдена")
    return _response(s)


@router.post("", response_model=ServiceResponse, dependencies=[Depends(require_role("admin"))])
async def create_service(data: ServiceCreate, session: AsyncSession = Depends(get_session)):
    svc = Service(**data.model_dump())
    repo = ServiceRepository(session)
    svc = await repo.create(svc)
    return _response(svc)


@router.put("/{service_id}", response_model=ServiceResponse, dependencies=[Depends(require_role("admin"))])
async def update_service(service_id: int, data: ServiceUpdate, session: AsyncSession = Depends(get_session)):
    repo = ServiceRepository(session)
    svc = await repo.get_by_id(service_id)
    if not svc:
        raise HTTPException(status_code=404, detail="Услуга не найдена")
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(svc, field, value)
    svc = await repo.update(svc)
    return _response(svc)


@router.delete("/{service_id}", dependencies=[Depends(require_role("admin"))])
async def delete_service(service_id: int, session: AsyncSession = Depends(get_session)):
    repo = ServiceRepository(session)
    svc = await repo.get_by_id(service_id)
    if not svc:
        raise HTTPException(status_code=404, detail="Услуга не найдена")
    if svc.appointments:
        raise HTTPException(status_code=400, detail="Нельзя удалить услугу, к которой есть записи. Деактивируйте её вместо удаления.")
    await repo.delete(svc)
    return {"detail": "Удалено"}
