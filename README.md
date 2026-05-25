# MarketHub

Учебный marketplace на Vue 3 + Vite, FastAPI, PostgreSQL, SQLAlchemy, Alembic и JWT авторизации.

## Docker

Окружение поднимает PostgreSQL 17, backend и frontend. При старте backend выполняет миграции Alembic, затем запускает сидер с тестовыми товарами.

```powershell
docker compose up --build
```

Запуск в фоне:

```powershell
docker compose up -d --build
```

Остановить контейнеры:

```powershell
docker compose down
```

Остановить контейнеры и удалить volume с базой:

```powershell
docker compose down -v
```

После запуска:

```text
Frontend: http://localhost:5173
Backend:  http://localhost:8000
API docs: http://localhost:8000/docs
```

PostgreSQL доступен с хоста:

```text
postgresql+psycopg://postgres:postgres@localhost:5432/marketplace
```

Внутри Docker backend подключается к базе так:

```text
postgresql+psycopg://postgres:postgres@postgres:5432/marketplace
```

## Миграции и сиды

Применить миграции локально:

```powershell
$env:DATABASE_URL="postgresql+psycopg://postgres:postgres@localhost:5432/marketplace"
alembic upgrade head
```

Запустить сидер локально:

```powershell
$env:DATABASE_URL="postgresql+psycopg://postgres:postgres@localhost:5432/marketplace"
python -m backend.seed
```

Сидер идемпотентный: повторный запуск добавляет только отсутствующие тестовые товары.

## Backend без Docker

Установить Python 3.14 и зависимости:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r backend\requirements.txt
```

Запустить API из корня проекта:

```powershell
$env:DATABASE_URL="postgresql+psycopg://postgres:postgres@localhost:5432/marketplace"
$env:JWT_SECRET_KEY="dev-secret-key"
alembic upgrade head
python -m backend.seed
python -m uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000
```

## Frontend без Docker

```powershell
npm install
npm run dev
```

Открыть:

```text
http://localhost:5173
```

Frontend использует `VITE_API_URL` для URL backend. Если переменная не задана, используется:

```text
http://localhost:8000
```

## API

Проверка:

```text
GET /health
```

Товары:

```text
GET  /products
POST /products
```

Регистрация:

```powershell
curl.exe -X POST http://localhost:8000/register `
  -H "Content-Type: application/json" `
  -d "{\"username\":\"student\",\"password\":\"password123\"}"
```

Вход:

```powershell
curl.exe -X POST http://localhost:8000/login `
  -H "Content-Type: application/json" `
  -d "{\"username\":\"student\",\"password\":\"password123\"}"
```

Protected endpoint:

```powershell
curl.exe http://localhost:8000/me -H "Authorization: Bearer <access_token>"
```

Пример создания товара:

```json
{
  "title": "New Product",
  "category": "Electronics",
  "price": 9990,
  "rating": 4.5,
  "orders": 0,
  "badge": "New",
  "image": "https://example.com/image.jpg"
}
```

## Build

```powershell
npm run build
```
