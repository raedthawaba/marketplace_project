"""
نموذج طلب إنشاء متجر
Store Request Model
"""
from sqlalchemy import Column, Integer, String, Boolean, DateTime, Text, ForeignKey
from sqlalchemy.sql import func
import enum

from app.database.database_connection import Base


class RequestStatus(str, enum.Enum):
    """تعداد حالات الطلبات"""
    PENDING = "pending"
    APPROVED = "approved"
    REJECTED = "rejected"


class RequestType(str, enum.Enum):
    """تعداد أنواع الطلبات"""
    MERCHANT = "merchant"
    DELIVERY = "delivery"


class StoreRequestModel(Base):
    """
    نموذج طلب إنشاء متجر

    هذا الجدول يتتبع طلبات إنشاء المتاجر التي تحتاج موافقة المسؤول
    """
    __tablename__ = "store_requests"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, unique=True)

    # معلومات المتجر المطلوب
    store_name = Column(String(100), nullable=False)
    store_description = Column(Text, nullable=True)
    store_address = Column(Text, nullable=True)
    store_logo = Column(String(500), nullable=True)  # رابط شعار المتجر
    store_banner = Column(String(500), nullable=True)  # رابط بانر المتجر

    # حالة الطلب
    status = Column(String(20), default=RequestStatus.PENDING.value, nullable=False)
    rejection_reason = Column(Text, nullable=True)  # سبب الرفض إن وجد

    # معلومات التاجر
    owner_name = Column(String(100), nullable=False)
    owner_phone = Column(String(20), nullable=True)
    owner_email = Column(String(255), nullable=False)

    # التواريخ
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    reviewed_at = Column(DateTime(timezone=True), nullable=True)
    reviewed_by = Column(Integer, ForeignKey("users.id"), nullable=True)  # من وافق/رفض

    def __repr__(self):
        return f"<StoreRequest(id={self.id}, user_id={self.user_id}, store_name='{self.store_name}', status='{self.status}')>"


class DeliveryRequestModel(Base):
    """
    نموذج طلب الانضمام كمندوب توصيل

    هذا الجدول يتتبع طلبات الانضمام كمندوب توصيل
    """
    __tablename__ = "delivery_requests"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, unique=True)

    # معلومات المركبة
    vehicle_type = Column(String(50), nullable=False)
    vehicle_model = Column(String(100), nullable=True)
    vehicle_color = Column(String(50), nullable=True)
    vehicle_plate = Column(String(50), nullable=True)
    license_number = Column(String(50), nullable=False)
    license_image = Column(String(500), nullable=True)  # صورة الرخصة

    # معلومات مندوب التوصيل
    full_name = Column(String(100), nullable=False)
    phone = Column(String(20), nullable=False)
    email = Column(String(255), nullable=False)

    # حالة الطلب
    status = Column(String(20), default=RequestStatus.PENDING.value, nullable=False)
    rejection_reason = Column(Text, nullable=True)

    # معلومات إضافية
    experience_years = Column(Integer, nullable=True)
    working_hours = Column(String(100), nullable=True)  # ساعات العمل المفضلة
    service_areas = Column(Text, nullable=True)  # المناطق التي يخدمها

    # التواريخ
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    reviewed_at = Column(DateTime(timezone=True), nullable=True)
    reviewed_by = Column(Integer, ForeignKey("users.id"), nullable=True)

    def __repr__(self):
        return f"<DeliveryRequest(id={self.id}, user_id={self.user_id}, vehicle_type='{self.vehicle_type}', status='{self.status}')>"
