# AI门店增长官小白运行指南

## 1. 默认用什么模型？

默认使用 DeepSeek：

```env
LLM_PROVIDER=deepseek
```

如果你没有填写任何 API Key，系统会自动使用 Mock demo，不会联网，也可以本地演示。

## 2. 如何填写 DeepSeek API Key？

打开项目根目录的 `.env` 文件，如果没有就复制 `.env.example` 为 `.env`。

填写：

```env
LLM_PROVIDER=deepseek
DEEPSEEK_API_KEY=你的DeepSeekKey
DEEPSEEK_BASE_URL=https://api.deepseek.com
DEEPSEEK_MODEL=deepseek-chat
```

## 3. 如何切换 OpenAI？

```env
LLM_PROVIDER=openai
OPENAI_API_KEY=你的OpenAIKey
OPENAI_BASE_URL=
OPENAI_MODEL=gpt-4.1-mini
```

## 4. 如何切换其他国内模型？

通义千问：

```env
LLM_PROVIDER=qwen
QWEN_API_KEY=你的通义千问Key
QWEN_BASE_URL=你的兼容接口地址
```

豆包：

```env
LLM_PROVIDER=doubao
DOUBAO_API_KEY=你的豆包Key
DOUBAO_BASE_URL=你的兼容接口地址
```

Kimi：

```env
LLM_PROVIDER=kimi
KIMI_API_KEY=你的KimiKey
KIMI_BASE_URL=https://api.moonshot.cn/v1
```

智谱 GLM：

```env
LLM_PROVIDER=glm
GLM_API_KEY=你的智谱GLMKey
GLM_BASE_URL=你的兼容接口地址
```

## 5. 没有 API Key 怎么运行？

什么都不用填。保持：

```env
LLM_PROVIDER=deepseek
DEEPSEEK_API_KEY=
```

系统会自动使用 MockLLMProvider。

## 6. 如何启动？

Docker 方式：

```powershell
docker compose up --build
```

只启动后端：

```powershell
cd apps\api
uvicorn app.main:app --reload
```
