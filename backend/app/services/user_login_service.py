"""
خدمة تسجيل الدخول
User Login Service
"""
from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from app.models.user_model_definition import UserModel, UserStatus
from app.schemas.user_login_request_schema import UserLoginRequestSchema
from app.schemas.user_response_schema import TokenResponseSchema, UserResponseSchema
from app.security.password_hashing_handler import password_handler
from app.security.jwt_token_generator import jwt_generator


class UserLoginService:
    """خدمة تسجيل الدخول"""

    def __init__(self, db: Session):
        self.db = db

    def get_user_by_email(self, email: str) -> UserModel | None:
        """الحصول على المستخدم بالبريد الإلكتروني"""
        return self.db.query(UserModel).filter(UserModel.email == email.lower()).first()

    def authenticate_user(self, login_data: UserLoginRequestSchema) -> TokenResponseSchema:
        """مصادقة المستخدم"""
        user = self.get_user_by_email(login_data.email)

        if not user:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="البريد الإلكتروني أو كلمة المرور غير صحيحة",
                headers={"WWW-Authenticate": "Bearer"}
            )

        if not password_handler.verify_password(login_data.password, user.password):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="البريد الإلكتروني أو كلمة المرور غير صحيحة",
                headers={"WWW-Authenticate": "Bearer"}
            )

        if not user.is_active:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="حسابك غير مفعل. يرجى انتظار موافقة الإدارة."
            )

        if user.status == UserStatus.PENDING.value:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="حسابك قيد المراجعة. يرجى انتظار موافقة الإدارة."
            )

        if user.status == UserStatus.REJECTED.value:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="تم رفض حسابك. يرجى التواصل مع الإدارة."
            )

        access_token = jwt_generator.create_access_token(user_id=user.id, role=user.role)
        user_response = UserResponseSchema.model_validate(user)

        return TokenResponseSchema(
            access_token=access_token,
            token_type="bearer",
            user=user_response
        )


def get_login_service(db: Session) -> UserLoginService:
    """دالة المصنع لـ UserLoginService"""
    return UserLoginService(db)
