"""
مسار تسجيل الدخول
User Login API Route
"""
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.database.database_session_manager import get_database_session
from app.schemas.user_login_request_schema import UserLoginRequestSchema
from app.schemas.user_response_schema import TokenResponseSchema
from app.services.user_login_service import UserLoginService

router = APIRouter(prefix="/auth", tags=["المصادقة"])


@router.post(
    "/login",
    response_model=TokenResponseSchema,
    status_code=status.HTTP_200_OK,
    summary="تسجيل الدخول",
    description="تسجيل الدخول والحصول على رمز JWT"
)
def login_user(
    login_data: UserLoginRequestSchema,
    db: Session = Depends(get_database_session)
) -> TokenResponseSchema:
    """
    تسجيل الدخول

    - **email**: البريد الإلكتروني المسجل
    - **password**: كلمة المرور

    يُرجع رمز الوصول JWT للاستخدام في الطلبات اللاحقة
    """
    service = UserLoginService(db)
    return service.authenticate_user(login_data)
