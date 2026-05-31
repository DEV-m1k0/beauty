# Салон красоты «Личный стилист»

Full-stack web-приложение для управления салоном красоты.

## Стек технологий

**Backend:** FastAPI, PostgreSQL, SQLAlchemy 2.0 (async), Alembic, JWT, Pydantic v2
**Frontend:** Vue 3 (Composition API), Vite, Tailwind CSS, Vue Router, Pinia, Axios
**Инфраструктура:** Docker, Docker Compose

## Быстрый старт

### 1. Клонировать и настроить

```bash
# Скопировать env-файлы (уже готовы для локальной разработки)
cp backend/.env.example backend/.env
cp frontend/.env.example frontend/.env
```

### 2. Запустить через Docker Compose

```bash
docker-compose up --build
```

### 3. Доступ

| Сервис | URL |
|--------|-----|
| Frontend | http://localhost:5173 |
| Backend API | http://localhost:8000 |
| Swagger UI | http://localhost:8000/api/docs |
| ReDoc | http://localhost:8000/api/redoc |

### 4. Тестовый администратор

При первом запуске автоматически создаются роли и администратор:

- **Email:** admin@salon.ru
- **Пароль:** admin123

## Структура проекта

```
salon/
├── backend/
│   ├── app/
│   │   ├── api/v1/endpoints/    # REST API маршруты
│   │   ├── core/                # Конфигурация, безопасность, зависимости
│   │   ├── db/                  # Сессия БД, seed-скрипт
│   │   ├── models/              # SQLAlchemy модели
│   │   ├── schemas/             # Pydantic схемы
│   │   ├── services/            # Бизнес-логика
│   │   ├── repositories/        # Слой доступа к данным
│   │   └── main.py              # Точка входа FastAPI
│   ├── alembic/                 # Миграции БД
│   ├── requirements.txt
│   └── Dockerfile
├── frontend/
│   ├── src/
│   │   ├── api/                 # API клиент и модули
│   │   ├── components/          # Переиспользуемые компоненты
│   │   ├── views/               # Страницы
│   │   ├── views/admin/         # Админ-панель
│   │   ├── stores/              # Pinia хранилища
│   │   ├── router/              # Маршрутизация
│   │   ├── composables/         # Композабли (toast и др.)
│   │   └── layouts/             # Макеты страниц
│   ├── package.json
│   └── Dockerfile
├── docker-compose.yml
└── README.md
```

## Переменные окружения

### Backend (.env)

| Переменная | Описание | По умолчанию |
|------------|----------|-------------|
| DATABASE_URL | URL подключения к PostgreSQL | postgresql+asyncpg://postgres:postgres@db:5432/salon |
| SECRET_KEY | Секретный ключ для JWT | super-secret-key-change-in-production |
| ALGORITHM | Алгоритм JWT | HS256 |
| ACCESS_TOKEN_EXPIRE_MINUTES | Время жизни токена | 1440 |
| CORS_ORIGINS | Разрешённые origins | ["http://localhost:5173"] |
| ADMIN_EMAIL | Email администратора | admin@salon.ru |
| ADMIN_PASSWORD | Пароль администратора | admin123 |

### Frontend (.env)

| Переменная | Описание | По умолчанию |
|------------|----------|-------------|
| VITE_API_URL | URL backend API | http://localhost:8000/api/v1 |

## API Endpoints

### Auth
- `POST /api/v1/auth/register` — регистрация клиента
- `POST /api/v1/auth/login` — вход
- `GET /api/v1/auth/me` — текущий пользователь

### Categories
- `GET /api/v1/categories` — список категорий
- `POST /api/v1/categories` — создать (admin)
- `PUT /api/v1/categories/{id}` — обновить (admin)
- `DELETE /api/v1/categories/{id}` — удалить (admin)

### Services
- `GET /api/v1/services` — список услуг
- `GET /api/v1/services/{id}` — одна услуга
- `POST /api/v1/services` — создать (admin)
- `PUT /api/v1/services/{id}` — обновить (admin)
- `DELETE /api/v1/services/{id}` — удалить (admin)

### Masters
- `GET /api/v1/masters` — список мастеров
- `GET /api/v1/masters/{id}` — один мастер
- `GET /api/v1/masters/{id}/schedule` — расписание мастера
- `POST /api/v1/masters` — добавить мастера (admin)
- `PUT /api/v1/masters/{id}` — обновить (admin)

### Appointments
- `POST /api/v1/appointments` — создать запись
- `GET /api/v1/appointments/my` — мои записи (клиент)
- `GET /api/v1/appointments/master/my` — записи мастера
- `PUT /api/v1/appointments/{id}/cancel` — отменить запись
- `GET /api/v1/appointments` — все записи (admin)
- `PUT /api/v1/appointments/{id}/status` — сменить статус (admin/master)

### Reviews
- `GET /api/v1/reviews` — все отзывы
- `POST /api/v1/reviews` — оставить отзыв (client)

### Working Hours
- `GET /api/v1/working-hours/master/{id}` — расписание мастера
- `POST /api/v1/working-hours` — добавить (admin)
- `PUT /api/v1/working-hours/{id}` — обновить (admin)
- `DELETE /api/v1/working-hours/{id}` — удалить (admin)

## Примеры запросов

### Регистрация

```bash
curl -X POST http://localhost:8000/api/v1/auth/register \
  -H "Content-Type: application/json" \
  -d '{"full_name": "Мария Иванова", "email": "maria@test.ru", "password": "123456"}'
```

### Вход

```bash
curl -X POST http://localhost:8000/api/v1/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email": "admin@salon.ru", "password": "admin123"}'
```

### Создание записи

```bash
curl -X POST http://localhost:8000/api/v1/appointments \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <TOKEN>" \
  -d '{"master_id": 1, "service_id": 1, "appointment_date": "2026-12-20", "start_time": "10:00:00"}'
```

## Роли и права

| Роль | Возможности |
|------|------------|
| **admin** | Полный доступ: управление услугами, категориями, мастерами, записями |
| **master** | Просмотр своих записей, смена статуса записей |
| **client** | Создание/отмена записей, отзывы, просмотр своих записей |

## Бизнес-валидация

- Нельзя записать на неактивную или несуществующую услугу
- Нельзя записать к несуществующему мастеру
- Нельзя создать запись вне рабочих часов мастера
- Нельзя создать пересекающуюся по времени запись
- Время окончания рассчитывается автоматически из длительности услуги
- Отзывы может оставлять только клиент
