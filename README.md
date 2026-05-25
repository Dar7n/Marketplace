# MarketHub

Учебный marketplace на Vue 3 + Vite, FastAPI, PostgreSQL, SQLAlchemy и JWT авторизации.

## Docker

Окружение использует:

- PostgreSQL 17
- Python 3.14 для backend

Запустить PostgreSQL и backend:

```powershell
docker compose up -d --build
```

Запустить только PostgreSQL:

```powershell
docker compose up -d postgres
```

База создается из `docker-compose.yml`:

```text
postgresql+psycopg://postgres:postgres@localhost:5432/marketplace
```

Внутри Docker backend подключается к базе так:

```text
postgresql+psycopg://postgres:postgres@postgres:5432/marketplace
```

API доступно на:

```text
http://localhost:8000
```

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
python -m uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000
```

При старте FastAPI создает таблицы `users` и `products`. Если таблица товаров пустая, добавляются демо-товары.

## Frontend

```powershell
npm install
npm run dev
```

Open:

```text
http://localhost:5173
```

The frontend uses `VITE_API_URL` for the backend URL. If it is not set, it uses:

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

Ответ содержит JWT токен:

```json
{
  "access_token": "...",
  "token_type": "bearer"
}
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
