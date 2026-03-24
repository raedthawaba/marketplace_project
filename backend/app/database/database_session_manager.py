"""
مدير جلسات قاعدة البيانات
Database Session Manager
"""
from typing import Generator
from sqlalchemy.orm import Session

from app.database.database_connection import SessionLocal


def get_database_session() -> Generator[Session, None, None]:
    """
    دالة تعتمد على حقن الجلسات
    تضمن التنظيف المناسب بعد كل طلب
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
