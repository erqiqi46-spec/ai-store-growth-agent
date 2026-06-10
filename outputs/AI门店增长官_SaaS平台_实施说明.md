# AI门店增长官 SaaS平台实施说明

已按实施蓝图生成可开发工程骨架。

## 已生成

- `apps/web`：Next.js 前端骨架，包含 Dashboard、门店、趋势雷达、网感公式、内容计划、AI导演、脚本、剪辑、发布、数据分析、设置页面。
- `apps/api`：FastAPI 后端骨架，包含 Auth、Stores、Trend Radar、AI Viral Sense、Content Planner、AI Director、Auto Script、Auto Edit、Auto Publish、Analytics 模块。
- `apps/api/app/db/schema.sql`：SaaS 主业务数据库 schema。
- `apps/api/app/ai/prompts`：LLM Prompt 文件。
- `apps/api/app/workers`：异步任务 worker 占位。
- `packages/shared-types`：前后端共享类型。
- `infra`：Docker nginx、AWS ECS/RDS/S3/Secrets、Terraform 初始骨架。
- `docker-compose.yml`：本地开发编排。

## 运行

```powershell
docker compose up --build
```

或分别启动：

```powershell
cd apps\api
uvicorn app.main:app --reload

cd apps\web
npm run dev
```

## 当前状态

当前实现为 MVP 工程骨架和 demo 契约：

- API 端点已覆盖完整产品链路。
- 前端页面已覆盖主导航与核心模块。
- AI 调用已统一为 LLM Provider 架构，默认 DeepSeek，无 API Key 时自动走 MockLLMProvider。
- 数据库表已覆盖 SaaS、计划、拍摄、脚本、剪辑、发布、分析和 AI Jobs。
- `stores` 已接入 SQLAlchemy repository，可写入/读取 PostgreSQL。
- `content_planner` 已接入 SQLAlchemy repository，可持久化 `content_plans` 和 `content_plan_items`。
- `ai_jobs` 已有 repository，可记录 AI 任务输入、输出、状态、错误和 token usage。
- `ai_director` 已接入 SQLAlchemy repository，可持久化 `shooting_projects` 和 `shooting_shots`。
- `GET /shooting-projects/{project_id}` 已从数据库读取项目和镜头清单。
- `PATCH /shooting-shots/{shot_id}/status` 已支持更新单个镜头状态。

下一步建议：

1. 将 `auto_script`、`auto_edit`、`auto_publish` 接入对应数据表。
2. 加入 Alembic migrations，替代直接执行 `schema.sql`。
3. 接入真实 DeepSeek structured JSON 调用，并把每次调用写入 `ai_jobs`。
4. 增加 FastAPI route tests，在安装依赖后验证数据库链路。

## LLM Provider 配置

默认：

```env
LLM_PROVIDER=deepseek
DEEPSEEK_API_KEY=
DEEPSEEK_BASE_URL=https://api.deepseek.com
```

没有任何 API Key 时，系统自动使用 Mock demo。

切换 OpenAI：

```env
LLM_PROVIDER=openai
OPENAI_API_KEY=你的OpenAIKey
```

切换国内模型：

```env
LLM_PROVIDER=qwen
QWEN_API_KEY=你的通义千问Key

LLM_PROVIDER=doubao
DOUBAO_API_KEY=你的豆包Key

LLM_PROVIDER=kimi
KIMI_API_KEY=你的KimiKey

LLM_PROVIDER=glm
GLM_API_KEY=你的智谱GLMKey
```
