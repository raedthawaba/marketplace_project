"""
مخطط طلب تسجيل الدخول
User Login Request Schema
"""
from pydantic import BaseModel, EmailStr, Field


class UserLoginRequestSchema(BaseModel):
    """مخطط طلب تسجيل الدخول"""
    email: EmailStr = Field(
        ...,
        description="البريد الإلكتروني للمستخدم",
        examples=["user@example.com"]
    )
    password: str = Field(
        ...,
        min_length=1,
        description="كلمة المرور",
        examples=["password123"]
    )

    class Config:
        json_schema_extra = {
            "example": {
                "email": "user@example.com",
                "password": "password123"
            }
        }
