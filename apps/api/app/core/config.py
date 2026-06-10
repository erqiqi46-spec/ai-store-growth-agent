from functools import lru_cache

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_env: str = "development"
    database_url: str = "postgresql+psycopg://postgres:postgres@localhost:5432/store_growth"
    redis_url: str = "redis://localhost:6379/0"
    llm_provider: str = "deepseek"
    deepseek_api_key: str = ""
    deepseek_base_url: str = "https://api.deepseek.com"
    deepseek_model: str = "deepseek-chat"
    openai_api_key: str = ""
    openai_base_url: str = ""
    openai_model: str = "gpt-4.1-mini"
    qwen_api_key: str = ""
    qwen_base_url: str = ""
    qwen_model: str = "qwen-plus"
    doubao_api_key: str = ""
    doubao_base_url: str = ""
    doubao_model: str = "doubao-pro-32k"
    kimi_api_key: str = ""
    kimi_base_url: str = "https://api.moonshot.cn/v1"
    kimi_model: str = "moonshot-v1-8k"
    glm_api_key: str = ""
    glm_base_url: str = ""
    glm_model: str = "glm-4-flash"
    jwt_secret: str = "change-me"
    aws_region: str = "us-east-1"
    aws_s3_bucket: str = "ai-store-growth-agent-dev"

    class Config:
        env_file = ".env"


@lru_cache
def get_settings() -> Settings:
    return Settings()
