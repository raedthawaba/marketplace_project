"""
مسار المستخدم الحالي
Get Current User API Route
"""
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.database.database_session_manager import get_database_session
from app.schemas.user_response_schema import UserResponseSchema
from app.services.user_get_current_service import UserGetCurrentService
from app.dependencies.auth_dependency_handler import get_current_user_id

router = APIRouter(prefix="/users", tags=["المستخدمون"])


@router.get(
    "/me",
    response_model=UserResponseSchema,
    status_code=status.HTTP_200_OK,
    summary="الحصول على بيانات المستخدم الحالي",
    description="الحصول على بيانات المستخدم المسجل الدخول حالياً"
)
def get_current_user(
    user_id: int = Depends(get_current_user_id),
    db: Session = Depends(get_database_session)
) -> UserResponseSchema:
    """
    الحصول على بيانات المستخدم الحالي

    يتطلب رمز JWT صالح في رأس Authorization:
    `Authorization: Bearer <token>`

    يُرجع بيانات الملف الشخصي للمستخدم (بدون كلمة المرور)
    """
    service = UserGetCurrentService(db)
    return service.get_current_user(user_id)
