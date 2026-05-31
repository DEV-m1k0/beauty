# Beauty Salon «Личный Стилист» — Архитектура

## Назначение
Платформа управления салоном красоты: каталог услуг и мастеров, запись клиентов на свободные слоты с учётом рабочих часов мастера, отзывы и админ-панель. Три роли: `admin`, `master`, `client`.

## Технологический стек

### Backend
- Python + **FastAPI 0.115**
- ORM: **SQLAlchemy 2.0 (async)** + `asyncpg`
- БД: **PostgreSQL 16-alpine**
- Авторизация: **JWT** (`python-jose`) + bcrypt (`passlib`)
- Миграции: **Alembic**
- Pydantic v2, lifespan-события для авто-сидинга

### Frontend
- **Vue 3** (Composition API)
- Сборщик: **Vite 6**
- State: **Pinia 2**
- Роутер: **Vue Router 4** (с auth- и admin-guards)
- HTTP: **Axios 1.7**
- UI: **Tailwind CSS 3.4**

### Инфраструктура (`docker-compose.yml`)
| Сервис | Образ | Порт | Назначение |
|---|---|---|---|
| `db` | `postgres:16-alpine` | 5432 | БД, healthcheck |
| `backend` | build `./backend` | 8000 | FastAPI, env-file `backend/.env`, depends_on `db.service_healthy` |
| `frontend` | build `./frontend` | 5173 | Vite dev-сервер, env-file `frontend/.env` |

## Структура каталогов
```
beauty-salon/
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── api/v1/
│   │   │   ├── router.py
│   │   │   └── endpoints/
│   │   │       ├── auth.py
│   │   │       ├── categories.py
│   │   │       ├── services.py
│   │   │       ├── masters.py
│   │   │       ├── appointments.py
│   │   │       ├── reviews.py
│   │   │       └── working_hours.py
│   │   ├── core/         # config, security, dependencies
│   │   ├── db/           # session, seed (admin@salon.ru / admin123)
│   │   ├── models/       # 9 файлов (по сущности)
│   │   ├── schemas/
│   │   ├── services/     # бизнес-логика
│   │   └── repositories/ # доступ к данным
│   ├── alembic/          # 4 миграции
│   ├── requirements.txt
│   └── Dockerfile
├── frontend/
│   ├── src/
│   │   ├── api/          # axios-клиент
│   │   ├── stores/       # Pinia (auth и т.д.)
│   │   ├── router/       # с guards (auth/admin)
│   │   ├── layouts/      # MainLayout, AdminLayout
│   │   ├── views/        # 12 + папка admin/
│   │   ├── components/
│   │   ├── composables/
│   │   └── main.js
│   └── Dockerfile
└── docker-compose.yml
```

## Модель данных
| Сущность | Назначение |
|---|---|
| `User` | Пользователь с привязкой к `Role` (admin/master/client) |
| `Role` | Справочник ролей |
| `Category` | Категория услуг |
| `Service` | Услуга (длительность, цена, категория) |
| `MasterProfile` | Профиль мастера (специализация, опыт), привязан к `User` |
| `WorkingHour` | Рабочие часы мастера (для проверки слотов) |
| `Appointment` | Запись клиента к мастеру на услугу со временем |
| `Review` | Отзыв клиента |

## API
Префикс: `/api/v1`. Подключён через `app/api/v1/router.py`.

**Auth** (`auth.py`)
- `POST /auth/register`, `POST /auth/login`, `GET /auth/me`

**Categories** (`categories.py`)
- `GET /categories`, `POST/PUT/DELETE /categories[/{id}]` *(admin)*

**Services** (`services.py`)
- `GET /services`, `GET /services/{id}`, `POST/PUT/DELETE` *(admin)*

**Masters** (`masters.py`)
- `GET /masters`, `GET /masters/{id}`, `GET /masters/{id}/schedule`
- `POST /masters`, `PUT /masters/{id}` *(admin)*

**Appointments** (`appointments.py`)
- `POST /appointments` — клиент создаёт запись
- `GET /appointments/my` — записи клиента
- `GET /appointments/master/my` — записи мастера
- `GET /appointments` — все *(admin)*
- `PUT /appointments/{id}/cancel`
- `PUT /appointments/{id}/status` *(admin/master)*

**Reviews** (`reviews.py`)
- `GET /reviews`, `POST /reviews` *(только client)*

**Working Hours** (`working_hours.py`)
- `GET /working-hours/master/{id}`
- `POST/PUT/DELETE /working-hours[/{id}]` *(admin)*

## Frontend: маршруты
Из `frontend/src/router/index.js`. Все страницы — дети `MainLayout`. Guards: `meta.auth` → `/login`, `meta.admin` → `/`.

| Путь | Доступ |
|---|---|
| `/` | публично |
| `/services`, `/masters`, `/reviews` | публично |
| `/login`, `/register`, `/privacy`, `/terms` | публично |
| `/profile` | auth |
| `/my-appointments`, `/new-appointment` | auth (client) |
| `/master/appointments` | auth (master) |
| `/admin` | admin |

`views/admin/` содержит `AdminPanel.vue` с подразделами админки.

## Ключевые фичи
- **Трёхролевая модель** `admin / master / client` — единственный из дипломов с ролью «мастер».
- **Working hours**: проверка пересечений и допустимых интервалов при создании записи.
- **Длительность услуги** автоматически считается во время бронирования.
- **Авто-сидинг** при старте: создаются роли и админ `admin@salon.ru / admin123`.
- **Бизнес-валидации**: запись только в активные услуги, к существующему мастеру, в его рабочие часы, без пересечения по времени.
- Отзывы могут оставлять только клиенты.

## Запуск
```bash
cp backend/.env.example backend/.env
cp frontend/.env.example frontend/.env
docker-compose up --build
```
- Frontend: <http://localhost:5173>
- API: <http://localhost:8000>
- Swagger: <http://localhost:8000/api/docs> · ReDoc: `/api/redoc`
- Админ: `admin@salon.ru` / `admin123`

## Замечания
- Чёткое слоение `repositories → services → endpoints` (из всех Vue-проектов — самый «канонический» layered-стиль).
- `requirements.txt` фиксирует SQLAlchemy 2.0 async; миграций всего 4.
- Volume `./backend:/app` — dev-режим с hot-reload (uvicorn внутри контейнера).
