"""
إعدادات تطبيق السوق
Application Configuration Settings
"""
from pydantic_settings import BaseSettings
from typing import Optional


class AppConfigSettings(BaseSettings):
    """إعدادات التطبيق باستخدام Pydantic"""

    # إعدادات التطبيق
    APP_NAME: str = "سوق - Marketplace API"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = True

    # إعدادات قاعدة البيانات
    DATABASE_URL: str = "sqlite:///./marketplace.db"

    # إعدادات JWT
    JWT_SECRET_KEY: str = "your-super-secret-key-change-in-production-minimum-32-characters"
    JWT_ALGORITHM: str = "HS256"
    JWT_ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 7  # 7 أيام

    # إعدادات API
    API_V1_PREFIX: str = "/api/v1"

    # إعدادات البريد الإلكتروني (لنسيت كلمة المرور)
    SMTP_HOST: str = "smtp.gmail.com"
    SMTP_PORT: int = 587
    SMTP_USER: str = "your-email@gmail.com"
    SMTP_PASSWORD: str = "your-app-password"

    class Config:
        env_file = ".env"
        case_sensitive = True


# إنشاء نسخة واحدة
settings = AppConfigSettings()
