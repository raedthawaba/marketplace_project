"""
مخططات المسؤول
Admin Schemas
"""
from pydantic import BaseModel, Field
from typing import Optional, List, Literal
from datetime import datetime


class UpdateUserStatusSchema(BaseModel):
    """مخطط تحديث حالة المستخدم"""
    user_id: int = Field(..., description="معرف المستخدم")
    status: Literal["pending", "approved", "rejected"] = Field(
        ...,
        description="الحالة الجديدة"
    )
    rejection_reason: Optional[str] = Field(
        None,
        description="سبب الرفض (إذا كان مرفوضاً)"
    )


class UserWithStatsSchema(BaseModel):
    """مخطط المستخدم مع الإحصائيات"""
    id: int
    name: str
    email: str
    role: str
    status: str
    is_active: bool
    created_at: datetime
    phone: Optional[str] = None

    class Config:
        from_attributes = True


class DashboardStatsSchema(BaseModel):
    """مخطط إحصائيات لوحة التحكم"""
    total_users: int = Field(..., description="إجمالي المستخدمين")
    total_merchants: int = Field(..., description="إجمالي التجار")
    total_delivery: int = Field(..., description="إجمالي مندوبي التوصيل")
    pending_merchants: int = Field(..., description="التجار في انتظار الموافقة")
    pending_delivery: int = Field(..., description="مندوب التوصيل في انتظار الموافقة")
    approved_users: int = Field(..., description="المستخدمين المعتمدين")
    rejected_users: int = Field(..., description="المستخدمين المرفوضين")


class AdminUserUpdateSchema(BaseModel):
    """مخطط تحديث المستخدم من قبل المسؤول"""
    name: Optional[str] = None
    phone: Optional[str] = None
    address: Optional[str] = None
    is_active: Optional[bool] = None
    status: Optional[str] = None
    store_name: Optional[str] = None
    store_description: Optional[str] = None
    store_address: Optional[str] = None
    vehicle_type: Optional[str] = None
    license_number: Optional[str] = None
