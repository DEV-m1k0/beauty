from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.dependencies import require_role
from app.db.session import get_session
from app.models.category import Category
from app.repositories.category_repo import CategoryRepository
from app.schemas.category import CategoryCreate, CategoryResponse, CategoryUpdate

router = APIRouter()


@router.get("", response_model=list[CategoryResponse])
async def list_categories(session: AsyncSession = Depends(get_session)):
    return await CategoryRepository(session).get_all()


@router.post("", response_model=CategoryResponse, dependencies=[Depends(require_role("admin"))])
async def create_category(data: CategoryCreate, session: AsyncSession = Depends(get_session)):
    cat = Category(name=data.name, description=data.description)
    return await CategoryRepository(session).create(cat)


@router.put("/{category_id}", response_model=CategoryResponse, dependencies=[Depends(require_role("admin"))])
async def update_category(category_id: int, data: CategoryUpdate, session: AsyncSession = Depends(get_session)):
    repo = CategoryRepository(session)
    cat = await repo.get_by_id(category_id)
    if not cat:
        raise HTTPException(status_code=404, detail="Категория не найдена")
    if data.name is not None:
        cat.name = data.name
    if data.description is not None:
        cat.description = data.description
    return await repo.update(cat)


@router.delete("/{category_id}", dependencies=[Depends(require_role("admin"))])
async def delete_category(category_id: int, session: AsyncSession = Depends(get_session)):
    repo = CategoryRepository(session)
    cat = await repo.get_by_id(category_id)
    if not cat:
        raise HTTPException(status_code=404, detail="Категория не найдена")
    await repo.delete(cat)
    return {"detail": "Удалено"}
