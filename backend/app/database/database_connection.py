"""
اتصال قاعدة البيانات
Database Connection Module
"""
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

from app.config.app_config_settings import settings

# إنشاء محرك SQLite
engine = create_engine(
    settings.DATABASE_URL,
    connect_args={"check_same_thread": False}
)

# إنشاء كلاس SessionLocal للجلسات
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# إنشاء كلاس Base للنماذج
Base = declarative_base()


def create_database_tables():
    """إنشاء جميع جداول قاعدة البيانات"""
    Base.metadata.create_all(bind=engine)
