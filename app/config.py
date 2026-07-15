from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    # Dify
    DIFY_API_KEY: str
    DIFY_BASE_URL: str = "https://api.dify.ai/v1"

    # DeepSeek（给 Agent 用）
    DEEPSEEK_API_KEY: str

    class Config:
        env_file = ".env"

settings = Settings()