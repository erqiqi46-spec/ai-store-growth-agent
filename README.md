# AI Store Growth Agent SaaS

AI门店增长官 SaaS 平台工程骨架。

## Stack

- Frontend: Next.js
- Backend: FastAPI
- Database: PostgreSQL
- AI: LLM Provider, DeepSeek by default, OpenAI optional
- Deploy: Docker + AWS

## Apps

```text
apps/web   Next.js frontend
apps/api   FastAPI backend
```

## Local Development

No API key is required for local demo. If no model key is configured, the backend
automatically uses `MockLLMProvider`.

```powershell
docker compose up --build
```

For API-only development:

```powershell
cd apps\api
uvicorn app.main:app --reload
```

For web-only development:

```powershell
cd apps\web
npm run dev
```

## MVP Flow

```text
Create store
-> Trend Radar
-> Viral Sense
-> Content Planner
-> AI Director
-> Auto Script
-> Auto Edit
-> Auto Publish
-> Data Analytics
```
