import asyncio

from sqlalchemy import select

from app.core.config import settings
from app.core.security import hash_password
from app.db.session import async_session_factory
from app.models.role import Role
from app.models.user import User


ROLES = ["admin", "master", "client"]


async def seed() -> None:
    async with async_session_factory() as session:
        for name in ROLES:
            exists = await session.scalar(select(Role).where(Role.name == name))
            if not exists:
                session.add(Role(name=name))
        await session.commit()

        admin_role = await session.scalar(select(Role).where(Role.name == "admin"))
        admin = await session.scalar(select(User).where(User.email == settings.ADMIN_EMAIL))
        if not admin:
            session.add(
                User(
                    full_name=settings.ADMIN_NAME,
                    email=settings.ADMIN_EMAIL,
                    hashed_password=hash_password(settings.ADMIN_PASSWORD),
                    role_id=admin_role.id,
                    is_active=True,
                )
            )
            await session.commit()
        print("Seed completed.")


if __name__ == "__main__":
    asyncio.run(seed())
