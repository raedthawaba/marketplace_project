"""
مخططات استجابة المستخدم
User Response Schemas
"""
from pydantic import BaseModel, EmailStr, Field
from datetime import datetime
from typing import Optional, Literal


class UserResponseSchema(BaseModel):
    """مخطط بيانات المستخدم في الاستجابة"""
    id: int = Field(..., description="معرف المستخدم")
    name: str = Field(..., description="الاسم الكامل")
    email: EmailStr = Field(..., description="البريد الإلكتروني")
    role: Literal["user", "merchant", "delivery", "admin"] = Field(..., description="دور المستخدم")
    status: Literal["pending", "approved", "rejected"] = Field(..., description="حالة الحساب")
    is_active: bool = Field(..., description="حالة النشاط")
    phone: Optional[str] = Field(None, description="رقم الهاتف")
    address: Optional[str] = Field(None, description="العنوان")
    store_name: Optional[str] = Field(None, description="اسم المتجر")
    store_description: Optional[str] = Field(None, description="وصف المتجر")
    store_address: Optional[str] = Field(None, description="عنوان المتجر")
    vehicle_type: Optional[str] = Field(None, description="نوع المركبة")
    license_number: Optional[str] = Field(None, description="رقم الرخصة")
    created_at: datetime = Field(..., description="تاريخ الإنشاء")

    class Config:
        from_attributes = True
        json_schema_extra = {
            "example": {
                "id": 1,
                "name": "أحمد علي",
                "email": "ahmed@example.com",
                "role": "user",
                "status": "approved",
                "is_active": True,
                "phone": "+966501234567",
                "address": "الرياض",
                "created_at": "2024-01-15T10:30:00Z"
            }
        }


class TokenResponseSchema(BaseModel):
    """مخطط استجابة رمز JWT"""
    access_token: str = Field(..., description="رمز الوصول JWT")
    token_type: str = Field(default="bearer", description="نوع الرمز")
    user: Optional[UserResponseSchema] = Field(None, description="بيانات المستخدم")

    class Config:
        json_schema_extra = {
            "example": {
                "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
                "token_type": "bearer"
            }
        }


class MessageResponseSchema(BaseModel):
    """مخطط استجابة رسالة بسيطة"""
    message: str = Field(..., description="رسالة الاستجابة")
    success: bool = Field(default=True, description="حالة العملية")

    class Config:
        json_schema_extra = {
            "example": {
                "message": "تم التسجيل بنجاح",
                "success": True
            }
        }
