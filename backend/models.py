from pydantic import BaseModel, EmailStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Form(BaseModel):
    name: str
    phone: str
    email: EmailStr
    comment: str


class BaseEnv(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env", env_file_encoding="utf-8", extra="ignore"
    )


class EmailEnv(BaseEnv):
    smtp_host: str
    smtp_port: int
    smtp_user: str
    smtp_password: str

    model_config = SettingsConfigDict(env_prefix="EMAIL_")


class Env:
    email: EmailEnv = EmailEnv()  # pyright: ignore[reportCallIssue]


env = Env()
