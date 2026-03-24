"""
مخطط طلب التسجيل
User Registration Request Schema
"""
from pydantic import BaseModel, EmailStr, Field, field_validator
from typing import Optional, Literal


class UserRegisterRequestSchema(BaseModel):
    """مخطط طلب تسجيل مستخدم جديد"""
    name: str = Field(
        ...,
        min_length=2,
        max_length=100,
        description="الاسم الكامل",
        examples=["أحمد علي"]
    )
    email: EmailStr = Field(
        ...,
        description="البريد الإلكتروني",
        examples=["user@example.com"]
    )
    password: str = Field(
        ...,
        min_length=6,
        max_length=100,
        description="كلمة المرور",
        examples=["password123"]
    )
    role: Literal["user", "merchant", "delivery"] = Field(
        default="user",
        description="دور المستخدم"
    )
    phone: Optional[str] = Field(None, description="رقم الهاتف")
    address: Optional[str] = Field(None, description="العنوان")

    # حقول إضافية للتاجر
    store_name: Optional[str] = Field(None, description="اسم المتجر")
    store_description: Optional[str] = Field(None, description="وصف المتجر")
    store_address: Optional[str] = Field(None, description="عنوان المتجر")

    # حقول إضافية لمندوب التوصيل
    vehicle_type: Optional[str] = Field(None, description="نوع المركبة")
    license_number: Optional[str] = Field(None, description="رقم الرخصة")

    @field_validator("name")
    @classmethod
    def validate_name(cls, v: str) -> str:
        """التحقق من الاسم"""
        v = v.strip()
        if not v:
            raise ValueError("الاسم لا يمكن أن يكون فارغاً")
        return v

    @field_validator("email")
    @classmethod
    def validate_email(cls, v: str) -> str:
        """تحويل البريد الإلكتروني إلى أحرف صغيرة"""
        return v.lower().strip()

    class Config:
        json_schema_extra = {
            "example": {
                "name": "أحمد علي",
                "email": "ahmed@example.com",
                "password": "password123",
                "role": "user",
                "phone": "+966501234567",
                "address": "الرياض، المملكة العربية السعودية"
            }
        }
