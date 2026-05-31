"""
Демо-сидер для салона красоты.

Заливает реалистичные данные:
  - 4 категории услуг (волосы, ногти, лицо, тело)
  - ~30 услуг с ценами и длительностью
  - 6 мастеров с расписанием (по дням недели)
  - 5 клиентов
  - ~15 записей на разные даты со статусами
  - ~18 отзывов

Запуск (в backend-контейнере):
  docker compose exec backend python -m app.db.seed_demo

Идемпотентен — не создаёт дубликаты.
"""
from __future__ import annotations

import asyncio
import datetime as dt
import random
from decimal import Decimal

from sqlalchemy import select, func

from app.core.config import settings
from app.core.security import hash_password
from app.db.session import async_session_factory
from app.models.appointment import Appointment
from app.models.category import Category
from app.models.master_profile import MasterProfile
from app.models.review import Review
from app.models.role import Role
from app.models.service import Service
from app.models.user import User
from app.models.working_hour import WorkingHour


CATEGORIES = [
    ("Волосы", "Стрижки, окрашивание, укладки, лечение и восстановление волос"),
    ("Ногти", "Маникюр, педикюр, дизайн и наращивание"),
    ("Лицо", "Уход за кожей лица, чистки, массаж, омолаживающие процедуры"),
    ("Тело", "Массаж, эпиляция, обёртывания, СПА-программы"),
]

# (name, category, price, duration_minutes, image_url)
SERVICES = [
    # Волосы
    ("Женская стрижка", "Волосы", 1500, 60, "https://images.unsplash.com/photo-1560066984-138dadb4c035?w=600"),
    ("Мужская стрижка", "Волосы", 900, 45, "https://images.unsplash.com/photo-1622286342621-4bd786c2447c?w=600"),
    ("Детская стрижка", "Волосы", 700, 30, "https://images.unsplash.com/photo-1503951914875-452162b0f3f1?w=600"),
    ("Окрашивание в один тон", "Волосы", 3500, 120, "https://images.unsplash.com/photo-1605497788044-5a32c7078486?w=600"),
    ("Сложное окрашивание (балаяж)", "Волосы", 6500, 180, "https://images.unsplash.com/photo-1522337360788-8b13dee7a37e?w=600"),
    ("Мелирование", "Волосы", 4500, 150, "https://images.unsplash.com/photo-1580618672591-eb180b1a973f?w=600"),
    ("Тонирование", "Волосы", 2500, 90, "https://images.unsplash.com/photo-1559599101-f09722fb4948?w=600"),
    ("Кератиновое выпрямление", "Волосы", 5500, 180, "https://images.unsplash.com/photo-1487412947147-5cebf100ffc2?w=600"),
    ("Ботокс для волос", "Волосы", 3800, 90, "https://images.unsplash.com/photo-1502823403499-6ccfcf4fb453?w=600"),
    ("Укладка", "Волосы", 1200, 45, "https://images.unsplash.com/photo-1595944003886-0e96d99d76dd?w=600"),
    # Ногти
    ("Классический маникюр", "Ногти", 1200, 60, "https://images.unsplash.com/photo-1604654894610-df63bc536371?w=600"),
    ("Аппаратный маникюр", "Ногти", 1500, 75, "https://images.unsplash.com/photo-1607779097040-26e80aa78e66?w=600"),
    ("Маникюр + покрытие гель-лак", "Ногти", 2200, 90, "https://images.unsplash.com/photo-1632345031435-8727f6897d53?w=600"),
    ("Наращивание ногтей", "Ногти", 3500, 150, "https://images.unsplash.com/photo-1610992015732-2449b76344bc?w=600"),
    ("Дизайн ногтей (за 1 ноготь)", "Ногти", 250, 15, "https://images.unsplash.com/photo-1604902396830-aca29e19b067?w=600"),
    ("Классический педикюр", "Ногти", 1800, 75, "https://images.unsplash.com/photo-1519415943484-9fa1873496d4?w=600"),
    ("Педикюр + гель-лак", "Ногти", 2800, 105, "https://images.unsplash.com/photo-1519014816548-bf5fe059798b?w=600"),
    # Лицо
    ("Чистка лица механическая", "Лицо", 2500, 75, "https://images.unsplash.com/photo-1570172619644-dfd03ed5d881?w=600"),
    ("Ультразвуковая чистка", "Лицо", 2200, 60, "https://images.unsplash.com/photo-1596178065887-1198b6148b2b?w=600"),
    ("Атравматичная чистка", "Лицо", 3500, 90, "https://images.unsplash.com/photo-1571019613454-1cb2f99b2d8b?w=600"),
    ("Альгинатная маска", "Лицо", 1800, 45, "https://images.unsplash.com/photo-1556228720-195a672e8a03?w=600"),
    ("Биоревитализация", "Лицо", 5500, 60, "https://images.unsplash.com/photo-1612349317150-e413f6a5b16d?w=600"),
    ("Массаж лица", "Лицо", 2000, 60, "https://images.unsplash.com/photo-1487412947147-5cebf100ffc2?w=600"),
    ("Пилинг химический", "Лицо", 3200, 60, "https://images.unsplash.com/photo-1612349317150-e413f6a5b16d?w=600"),
    # Тело
    ("Классический массаж 60 мин", "Тело", 2500, 60, "https://images.unsplash.com/photo-1544161515-4ab6ce6db874?w=600"),
    ("Антицеллюлитный массаж 60 мин", "Тело", 3000, 60, "https://images.unsplash.com/photo-1540555700478-4be289fbecef?w=600"),
    ("Лимфодренажный массаж 90 мин", "Тело", 3800, 90, "https://images.unsplash.com/photo-1519823551278-64ac92734fb1?w=600"),
    ("Шугаринг ноги полностью", "Тело", 2200, 75, "https://images.unsplash.com/photo-1596178065887-1198b6148b2b?w=600"),
    ("Шугаринг бикини глубокое", "Тело", 1800, 45, "https://images.unsplash.com/photo-1556228720-195a672e8a03?w=600"),
    ("Лазерная эпиляция (зона)", "Тело", 2500, 30, "https://images.unsplash.com/photo-1570172619644-dfd03ed5d881?w=600"),
    ("СПА-обёртывание шоколадное", "Тело", 4500, 120, "https://images.unsplash.com/photo-1487412947147-5cebf100ffc2?w=600"),
]

# (full_name, email, phone, specialization, exp_years, bio, photo_url)
MASTERS = [
    (
        "Анна Соколова", "anna.sokolova@salon.ru", "+79161234501",
        "Парикмахер-стилист, колорист", 8,
        "Сертифицированный колорист L'Oréal Professionnel. Специализация — сложные окрашивания, омбре, балаяж. Работаю на премиальных красителях.",
        "https://images.unsplash.com/photo-1580489944761-15a19d654956?w=400",
    ),
    (
        "Мария Петрова", "maria.petrova@salon.ru", "+79161234502",
        "Парикмахер, специалист по уходу", 6,
        "Стажировалась в London. Делаю классические и креативные стрижки, ботокс, кератин. Подберу уход под ваш тип волос.",
        "https://images.unsplash.com/photo-1494790108377-be9c29b29330?w=400",
    ),
    (
        "Екатерина Иванова", "ekaterina.ivanova@salon.ru", "+79161234503",
        "Мастер маникюра и педикюра", 5,
        "Аппаратный и комбинированный маникюр. Работаю с гипоаллергенными покрытиями. Художественный дизайн любой сложности.",
        "https://images.unsplash.com/photo-1438761681033-6461ffad8d80?w=400",
    ),
    (
        "Ольга Кузнецова", "olga.kuznetsova@salon.ru", "+79161234504",
        "Косметолог-эстетист", 10,
        "Высшее медицинское образование. Чистки, пилинги, инъекционные методики. Подбираю программу ухода под индивидуальный тип кожи.",
        "https://images.unsplash.com/photo-1487412720507-e7ab37603c6f?w=400",
    ),
    (
        "Дарья Смирнова", "darya.smirnova@salon.ru", "+79161234505",
        "Массажист, СПА-терапевт", 7,
        "Сертифицированный специалист по классическому, лимфодренажному и антицеллюлитному массажу. Авторская СПА-программа.",
        "https://images.unsplash.com/photo-1534528741775-53994a69daeb?w=400",
    ),
    (
        "Юлия Морозова", "yulia.morozova@salon.ru", "+79161234506",
        "Мастер депиляции, бровист", 4,
        "Шугаринг и восковая депиляция. Архитектура и окрашивание бровей хной/краской. Безболезненные техники.",
        "https://images.unsplash.com/photo-1517841905240-472988babdf9?w=400",
    ),
]

# Клиенты
CLIENTS = [
    ("Анна Иванова", "anna@example.com", "+79161112233"),
    ("Мария Петрова", "maria@example.com", "+79162223344"),
    ("Елена Сидорова", "elena@example.com", "+79163334455"),
    ("Ольга Кузнецова", "olga@example.com", "+79164445566"),
    ("Татьяна Морозова", "tatyana@example.com", "+79165556677"),
]

REVIEW_TEXTS = [
    "Очень довольна результатом! Мастер настоящий профессионал, всё подробно объяснил.",
    "Хожу уже полгода — каждый раз отличный результат. Рекомендую!",
    "Записалась первый раз и осталась в восторге. Атмосфера супер, сервис на уровне.",
    "Спасибо большое! Цвет получился именно такой, как я хотела.",
    "Очень аккуратно и быстро. Никакой боли, всё деликатно.",
    "Лучший мастер из всех, у кого я была. Всегда учитывает пожелания.",
    "Стрижка держит форму уже месяц. Качественная работа!",
    "Чувствую кожу обновлённой после процедуры. Запишусь ещё.",
    "Мастер вежливый, обходительный, чай-кофе предложили. Приятная мелочь!",
    "Цена-качество отличное, по сравнению с соседними салонами тут гораздо лучше.",
    "Маникюр держится 3 недели — это рекорд. Очень довольна.",
    "Делала балаяж — оттенок получился натуральный и мягкий, как просила.",
    "Спокойная атмосфера, профессионально, без навязывания доп. услуг.",
    "Массаж был великолепен — расслабилась полностью. Спасибо!",
    "Всё чётко по записи, никаких задержек. Уважаю такой подход.",
    "Дочке (7 лет) очень понравилась стрижка. Будем приходить ещё.",
    "Чистка прошла без боли и красноты. Кожа стала заметно чище.",
    "Запись через сайт удобная, напоминание пришло — всё на уровне.",
]


async def already_seeded(session) -> bool:
    n = await session.scalar(select(func.count()).select_from(Service))
    return (n or 0) > 5


async def seed_roles_and_admin(session) -> dict[str, Role]:
    role_map: dict[str, Role] = {}
    for name in ("admin", "master", "client"):
        role = await session.scalar(select(Role).where(Role.name == name))
        if not role:
            role = Role(name=name)
            session.add(role)
            await session.flush()
        role_map[name] = role

    admin = await session.scalar(select(User).where(User.email == settings.ADMIN_EMAIL))
    if not admin:
        session.add(
            User(
                full_name=getattr(settings, "ADMIN_NAME", "Администратор"),
                email=settings.ADMIN_EMAIL,
                hashed_password=hash_password(settings.ADMIN_PASSWORD),
                role_id=role_map["admin"].id,
                is_active=True,
            )
        )
    return role_map


async def seed_categories(session) -> dict[str, Category]:
    cmap: dict[str, Category] = {}
    for name, desc in CATEGORIES:
        cat = await session.scalar(select(Category).where(Category.name == name))
        if not cat:
            cat = Category(name=name, description=desc)
            session.add(cat)
            await session.flush()
        cmap[name] = cat
    return cmap


async def seed_services(session, cmap: dict[str, Category]) -> list[Service]:
    services = []
    for name, cat_name, price, dur, img in SERVICES:
        existing = await session.scalar(select(Service).where(Service.name == name))
        if existing:
            services.append(existing)
            continue
        s = Service(
            name=name,
            description=f"Профессиональная услуга в категории «{cat_name}». Используются качественные материалы и проверенные техники.",
            price=Decimal(str(price)),
            duration_minutes=dur,
            category_id=cmap[cat_name].id,
            image_url=img,
            is_active=True,
        )
        session.add(s)
        services.append(s)
    await session.flush()
    return services


async def seed_masters(session, role_map: dict[str, Role]) -> list[MasterProfile]:
    masters: list[MasterProfile] = []
    for full_name, email, phone, spec, exp, bio, photo in MASTERS:
        u = await session.scalar(select(User).where(User.email == email))
        if not u:
            u = User(
                full_name=full_name,
                email=email,
                phone=phone,
                hashed_password=hash_password("master123"),
                role_id=role_map["master"].id,
                is_active=True,
            )
            session.add(u)
            await session.flush()

        mp = await session.scalar(select(MasterProfile).where(MasterProfile.user_id == u.id))
        if not mp:
            mp = MasterProfile(
                user_id=u.id,
                specialization=spec,
                experience_years=exp,
                bio=bio,
                photo_url=photo,
            )
            session.add(mp)
            await session.flush()

            # Расписание: пн-пт 10-20, сб 11-18, вс выходной
            for weekday in range(7):
                if weekday == 6:
                    wh = WorkingHour(
                        master_id=mp.id, weekday=weekday,
                        start_time=dt.time(0, 0), end_time=dt.time(0, 0),
                        is_day_off=True,
                    )
                elif weekday == 5:
                    wh = WorkingHour(
                        master_id=mp.id, weekday=weekday,
                        start_time=dt.time(11, 0), end_time=dt.time(18, 0),
                        is_day_off=False,
                    )
                else:
                    wh = WorkingHour(
                        master_id=mp.id, weekday=weekday,
                        start_time=dt.time(10, 0), end_time=dt.time(20, 0),
                        is_day_off=False,
                    )
                session.add(wh)
        masters.append(mp)
    await session.flush()
    return masters


async def seed_clients(session, role_map: dict[str, Role]) -> list[User]:
    clients: list[User] = []
    for full_name, email, phone in CLIENTS:
        u = await session.scalar(select(User).where(User.email == email))
        if not u:
            u = User(
                full_name=full_name,
                email=email,
                phone=phone,
                hashed_password=hash_password("user12345"),
                role_id=role_map["client"].id,
                is_active=True,
            )
            session.add(u)
            await session.flush()
        clients.append(u)
    return clients


async def seed_appointments(session, clients, masters, services) -> None:
    # Несколько прошедших, текущих и будущих записей с разными статусами
    today = dt.date.today()
    rng = random.Random(42)

    plan = [
        # offset_days, status
        (-30, "completed"), (-25, "completed"), (-20, "completed"),
        (-15, "completed"), (-10, "completed"), (-7, "completed"),
        (-3, "cancelled"), (-1, "completed"),
        (1, "created"), (2, "created"), (3, "confirmed"),
        (5, "created"), (7, "confirmed"), (10, "created"),
        (14, "created"),
    ]
    for offset, status in plan:
        client = rng.choice(clients)
        master = rng.choice(masters)
        service = rng.choice(services)
        appt_date = today + dt.timedelta(days=offset)
        start_h = rng.choice([10, 11, 12, 13, 14, 15, 16, 17])
        start = dt.time(start_h, 0)
        end_minutes = start_h * 60 + service.duration_minutes
        end = dt.time(end_minutes // 60 % 24, end_minutes % 60)
        a = Appointment(
            client_id=client.id,
            master_id=master.id,
            service_id=service.id,
            appointment_date=appt_date,
            start_time=start,
            end_time=end,
            status=status,
            comment=None if rng.random() < 0.7 else "Прошу учесть, что у меня чувствительная кожа.",
        )
        session.add(a)
    await session.flush()


async def seed_reviews(session, clients, masters) -> None:
    rng = random.Random(7)
    for i, text in enumerate(REVIEW_TEXTS):
        rev = Review(
            client_id=rng.choice(clients).id,
            master_id=rng.choice(masters).id,
            rating=rng.choice([4, 5, 5, 5, 5]),
            text=text,
        )
        session.add(rev)


async def main() -> None:
    print("[seed_demo] beauty-salon — старт")
    async with async_session_factory() as session:
        if await already_seeded(session):
            print("[seed_demo] уже засеяно — пропускаю")
            return
        role_map = await seed_roles_and_admin(session)
        await session.flush()
        cmap = await seed_categories(session)
        services = await seed_services(session, cmap)
        masters = await seed_masters(session, role_map)
        clients = await seed_clients(session, role_map)
        await session.flush()
        await seed_appointments(session, clients, masters, services)
        await seed_reviews(session, clients, masters)
        await session.commit()
    print(f"[seed_demo] готово: {len(SERVICES)} услуг, {len(MASTERS)} мастеров, "
          f"{len(CLIENTS)} клиентов, {len(REVIEW_TEXTS)} отзывов")


if __name__ == "__main__":
    asyncio.run(main())
