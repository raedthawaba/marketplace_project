"""
مخططات نسيت كلمة المرور
Forgot Password Schemas
"""
from pydantic import BaseModel, EmailStr, Field
from typing import Optional


class ForgotPasswordRequestSchema(BaseModel):
    """مخطط طلب نسيت كلمة المرور"""
    email: EmailStr = Field(
        ...,
        description="البريد الإلكتروني المسجل",
        examples=["user@example.com"]
    )

    class Config:
        json_schema_extra = {
            "example": {
                "email": "user@example.com"
            }
        }


class ResetPasswordRequestSchema(BaseModel):
    """مخطط إعادة تعيين كلمة المرور"""
    token: str = Field(
        ...,
        description="رمز إعادة التعيين",
        examples=["abc123xyz"]
    )
    new_password: str = Field(
        ...,
        min_length=6,
        max_length=100,
        description="كلمة المرور الجديدة",
        examples=["newpassword123"]
    )

    class Config:
        json_schema_extra = {
            "example": {
                "token": "abc123xyz",
                "new_password": "newpassword123"
            }
        }


class ChangePasswordRequestSchema(BaseModel):
    """مخطط تغيير كلمة المرور"""
    current_password: str = Field(
        ...,
        description="كلمة المرور الحالية",
        examples=["oldpassword123"]
    )
    new_password: str = Field(
        ...,
        min_length=6,
        max_length=100,
        description="كلمة المرور الجديدة",
        examples=["newpassword123"]
    )

    class Config:
        json_schema_extra = {
            "example": {
                "current_password": "oldpassword123",
                "new_password": "newpassword123"
            }
        }
