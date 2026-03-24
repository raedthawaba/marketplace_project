"""
مسار تسجيل المستخدم
User Registration API Route
"""
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.database.database_session_manager import get_database_session
from app.schemas.user_register_request_schema import UserRegisterRequestSchema
from app.schemas.user_response_schema import UserResponseSchema, MessageResponseSchema
from app.services.user_register_service import UserRegisterService

router = APIRouter(prefix="/auth", tags=["المصادقة"])


@router.post(
    "/register",
    response_model=UserResponseSchema,
    status_code=status.HTTP_201_CREATED,
    summary="تسجيل مستخدم جديد",
    description="إنشاء حساب مستخدم جديد في النظام"
)
def register_user(
    user_data: UserRegisterRequestSchema,
    db: Session = Depends(get_database_session)
) -> UserResponseSchema:
    """
    تسجيل مستخدم جديد

    - **name**: الاسم الكامل (2-100 حرف)
    - **email**: البريد الإلكتروني (يجب أن يكون فريداً)
    - **password**: كلمة المرور (6 أحرف على الأقل)
    - **role**: دور المستخدم - user, merchant, أو delivery
    """
    service = UserRegisterService(db)
    return service.register_user(user_data)
