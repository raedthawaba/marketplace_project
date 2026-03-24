"""
تعريف نموذج المستخدم
User Model Definition
"""
from sqlalchemy import Column, Integer, String, Boolean, DateTime, Enum, Text
from sqlalchemy.sql import func
import enum

from app.database.database_connection import Base


class UserRole(str, enum.Enum):
    """تعداد أدوار المستخدمين"""
    USER = "user"
    MERCHANT = "merchant"
    DELIVERY = "delivery"
    ADMIN = "admin"


class UserStatus(str, enum.Enum):
    """تعداد حالات المستخدمين"""
    PENDING = "pending"
    APPROVED = "approved"
    REJECTED = "rejected"


class UserModel(Base):
    """
    نموذج مستخدم قاعدة البيانات

    الحقول:
        id: المفتاح الأساسي
        name: الاسم الكامل
        email: البريد الإلكتروني
        password: كلمة المرور المشفرة
        role: دور المستخدم
        status: حالة الحساب (للمتاجر والمندوبين)
        is_active: حالة الحساب
        phone: رقم الهاتف
        address: العنوان
        created_at: تاريخ الإنشاء
    """
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String(100), nullable=False)
    email = Column(String(255), unique=True, index=True, nullable=False)
    password = Column(String(255), nullable=False)
    role = Column(String(20), default=UserRole.USER.value, nullable=False)
    status = Column(String(20), default=UserStatus.APPROVED.value, nullable=False)
    is_active = Column(Boolean, default=True, nullable=False)

    # حقول إضافية
    phone = Column(String(20), nullable=True)
    address = Column(Text, nullable=True)

    # حقول المتجر (للتاجر)
    store_name = Column(String(100), nullable=True)
    store_description = Column(Text, nullable=True)
    store_address = Column(Text, nullable=True)

    # حقول مندوب التوصيل
    vehicle_type = Column(String(50), nullable=True)
    license_number = Column(String(50), nullable=True)

    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)

    def __repr__(self):
        return f"<User(id={self.id}, email='{self.email}', role='{self.role}')>"
