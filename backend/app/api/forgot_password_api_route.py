"""
مسار نسيت كلمة المرور
Forgot Password API Route
"""
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.database.database_session_manager import get_database_session
from app.schemas.forgot_password_schema import (
    ForgotPasswordRequestSchema,
    ResetPasswordRequestSchema,
    ChangePasswordRequestSchema
)
from app.schemas.user_response_schema import MessageResponseSchema
from app.services.forgot_password_service import ForgotPasswordService
from app.dependencies.auth_dependency_handler import get_current_user_id

router = APIRouter(prefix="/auth", tags=["نسيت كلمة المرور"])


@router.post(
    "/forgot-password",
    response_model=MessageResponseSchema,
    status_code=status.HTTP_200_OK,
    summary="نسيت كلمة المرور",
    description="إرسال رابط إعادة تعيين كلمة المرور"
)
def forgot_password(
    request: ForgotPasswordRequestSchema,
    db: Session = Depends(get_database_session)
) -> MessageResponseSchema:
    """
    نسيت كلمة المرور

    - **email**: البريد الإلكتروني المسجل في النظام

    سيتم إرسال رابط إعادة تعيين كلمة المرور إلى البريد الإلكتروني
    """
    service = ForgotPasswordService(db)
    token = service.create_reset_token(request.email)

    # في الإنتاج، هنا سيتم إرسال البريد الإلكتروني
    # حالياً نرجع رسالة نجاح
    return MessageResponseSchema(
        message="تم إرسال رابط إعادة تعيين كلمة المرور إلى بريدك الإلكتروني",
        success=True
    )


@router.post(
    "/reset-password",
    response_model=MessageResponseSchema,
    status_code=status.HTTP_200_OK,
    summary="إعادة تعيين كلمة المرور",
    description="تعيين كلمة مرور جديدة باستخدام الرمز"
)
def reset_password(
    request: ResetPasswordRequestSchema,
    db: Session = Depends(get_database_session)
) -> MessageResponseSchema:
    """
    إعادة تعيين كلمة المرور

    - **token**: رمز إعادة التعيين المستلم في البريد الإلكتروني
    - **new_password**: كلمة المرور الجديدة
    """
    service = ForgotPasswordService(db)
    service.reset_password(request)

    return MessageResponseSchema(
        message="تم تغيير كلمة المرور بنجاح",
        success=True
    )


@router.post(
    "/change-password",
    response_model=MessageResponseSchema,
    status_code=status.HTTP_200_OK,
    summary="تغيير كلمة المرور",
    description="تغيير كلمة المرور للمستخدم الحالي"
)
def change_password(
    request: ChangePasswordRequestSchema,
    user_id: int = Depends(get_current_user_id),
    db: Session = Depends(get_database_session)
) -> MessageResponseSchema:
    """
    تغيير كلمة المرور

    - **current_password**: كلمة المرور الحالية
    - **new_password**: كلمة المرور الجديدة

    يتطلب تسجيل الدخول مسبقاً
    """
    service = ForgotPasswordService(db)
    service.change_password(user_id, request.current_password, request.new_password)

    return MessageResponseSchema(
        message="تم تغيير كلمة المرور بنجاح",
        success=True
    )
