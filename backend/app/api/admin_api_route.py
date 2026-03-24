"""
مسارات المسؤول
Admin API Routes
"""
from fastapi import APIRouter, Depends, status, Query
from sqlalchemy.orm import Session
from typing import Optional

from app.database.database_session_manager import get_database_session
from app.schemas.user_response_schema import UserResponseSchema, MessageResponseSchema
from app.schemas.admin_schemas import (
    UpdateUserStatusSchema,
    UserWithStatsSchema,
    DashboardStatsSchema,
    AdminUserUpdateSchema
)
from app.services.admin_service import AdminService
from app.dependencies.auth_dependency_handler import (
    get_current_user_id,
    get_current_user_role,
    require_admin_role
)

router = APIRouter(prefix="/admin", tags=["الإدارة"])


@router.get(
    "/dashboard/stats",
    response_model=DashboardStatsSchema,
    status_code=status.HTTP_200_OK,
    summary="إحصائيات لوحة التحكم",
    description="الحصول على إحصائيات عامة للنظام"
)
def get_dashboard_stats(
    role: str = Depends(require_admin_role),
    db: Session = Depends(get_database_session)
) -> DashboardStatsSchema:
    """
    إحصائيات لوحة التحكم

    يتطلب دور المسؤول
    """
    service = AdminService(db)
    return service.get_dashboard_stats()


@router.get(
    "/users",
    response_model=list[UserWithStatsSchema],
    status_code=status.HTTP_200_OK,
    summary="الحصول على جميع المستخدمين",
    description="قائمة بجميع المستخدمين مع إمكانية الفلترة"
)
def get_all_users(
    skip: int = Query(0, ge=0, description="عدد السجلات للتخطي"),
    limit: int = Query(100, ge=1, le=1000, description="عدد السجلات"),
    role: Optional[str] = Query(None, description="فلترة حسب الدور"),
    user_status: Optional[str] = Query(None, description="فلترة حسب الحالة"),
    db: Session = Depends(get_database_session),
    admin_role: str = Depends(require_admin_role)
) -> list[UserWithStatsSchema]:
    """
    الحصول على جميع المستخدمين

    - **skip**: عدد السجلات للتخطي (للتقسيم)
    - **limit**: عدد السجلات المراد جلبها
    - **role**: فلترة حسب الدور (user/merchant/delivery)
    - **status**: فلترة حسب الحالة (pending/approved/rejected)

    يتطلب دور المسؤول
    """
    service = AdminService(db)
    return service.get_all_users(skip=skip, limit=limit, role=role, status=user_status)


@router.get(
    "/users/{user_id}",
    response_model=UserResponseSchema,
    status_code=status.HTTP_200_OK,
    summary="الحصول على مستخدم بالمعرف",
    description="جلب بيانات مستخدم محدد"
)
def get_user_by_id(
    user_id: int,
    db: Session = Depends(get_database_session),
    admin_role: str = Depends(require_admin_role)
) -> UserResponseSchema:
    """
    الحصول على مستخدم بالمعرف

    يتطلب دور المسؤول
    """
    service = AdminService(db)
    user = service.get_user_by_id(user_id)

    if not user:
        from fastapi import HTTPException
        raise HTTPException(status_code=404, detail="المستخدم غير موجود")

    return UserResponseSchema.model_validate(user)


@router.put(
    "/users/{user_id}/status",
    response_model=UserResponseSchema,
    status_code=status.HTTP_200_OK,
    summary="تحديث حالة المستخدم",
    description="تغيير حالة مستخدم (موافقة/رفض/معلق)"
)
def update_user_status(
    user_id: int,
    data: UpdateUserStatusSchema,
    db: Session = Depends(get_database_session),
    admin_role: str = Depends(require_admin_role)
) -> UserResponseSchema:
    """
    تحديث حالة المستخدم

    - **user_id**: معرف المستخدم
    - **status**: الحالة الجديدة (pending/approved/rejected)
    - **rejection_reason**: سبب الرفض (اختياري)

    يتطلب دور المسؤول
    """
    data.user_id = user_id
    service = AdminService(db)
    user = service.update_user_status(data)
    return UserResponseSchema.model_validate(user)


@router.put(
    "/users/{user_id}",
    response_model=UserResponseSchema,
    status_code=status.HTTP_200_OK,
    summary="تحديث بيانات المستخدم",
    description="تعديل بيانات مستخدم"
)
def update_user(
    user_id: int,
    data: AdminUserUpdateSchema,
    db: Session = Depends(get_database_session),
    admin_role: str = Depends(require_admin_role)
) -> UserResponseSchema:
    """
    تحديث بيانات المستخدم

    يتطلب دور المسؤول
    """
    service = AdminService(db)
    user = service.update_user(user_id, data)
    return UserResponseSchema.model_validate(user)


@router.delete(
    "/users/{user_id}",
    response_model=MessageResponseSchema,
    status_code=status.HTTP_200_OK,
    summary="حذف مستخدم",
    description="حذف مستخدم من النظام"
)
def delete_user(
    user_id: int,
    db: Session = Depends(get_database_session),
    admin_role: str = Depends(require_admin_role)
) -> MessageResponseSchema:
    """
    حذف مستخدم

    يتطلب دور المسؤول
    """
    service = AdminService(db)
    service.delete_user(user_id)
    return MessageResponseSchema(message="تم حذف المستخدم بنجاح", success=True)


# مسارات التاجر والمندوب
@router.get(
    "/pending/merchants",
    response_model=list[UserResponseSchema],
    status_code=status.HTTP_200_OK,
    summary="التجار في انتظار الموافقة",
    description="قائمة التجار المنتظرين موافقة"
)
def get_pending_merchants(
    db: Session = Depends(get_database_session),
    admin_role: str = Depends(require_admin_role)
) -> list[UserResponseSchema]:
    """
    التجار في انتظار الموافقة

    يتطلب دور المسؤول
    """
    service = AdminService(db)
    users = service.get_all_users(role="merchant", status="pending")
    return [UserResponseSchema.model_validate(u) for u in users]


@router.get(
    "/pending/delivery",
    response_model=list[UserResponseSchema],
    status_code=status.HTTP_200_OK,
    summary="مندوب التوصيل في انتظار الموافقة",
    description="قائمة مندوبي التوصيل المنتظرين موافقة"
)
def get_pending_delivery(
    db: Session = Depends(get_database_session),
    admin_role: str = Depends(require_admin_role)
) -> list[UserResponseSchema]:
    """
    مندوب التوصيل في انتظار الموافقة

    يتطلب دور المسؤول
    """
    service = AdminService(db)
    users = service.get_all_users(role="delivery", status="pending")
    return [UserResponseSchema.model_validate(u) for u in users]
